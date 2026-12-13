"""Pool discovery + per-pool position construction (the `scan` command)."""
from __future__ import annotations

import json
import re
import time
from datetime import datetime, timezone

from . import analytics, config as C, onchain, sources

STOCK_RE = re.compile(C.STOCK_PATTERN, re.I)


# ---------------------------------------------------------------- llama prep
def _symbol_parts(symbol: str) -> tuple[str, str]:
    parts = re.split(r"[-/ ]+", symbol.strip())
    if len(parts) >= 2:
        return parts[0], parts[1]
    return symbol.strip(), ""


def _pair_key(a: str, b: str) -> tuple[str, str]:
    return tuple(sorted([a.upper(), b.upper()]))


def _priority_bonus(a: str, b: str) -> float:
    key = _pair_key(a, b)
    for p in C.PRIORITY_PAIRS:
        if key == _pair_key(*p):
            return 1.0
    return 0.0


def prefilter(pools: list[dict], *, chain: str | None = None,
              stock: bool = False) -> list[dict]:
    """Cheap Llama-only filter + ranking. Returns candidates with a `prescore`."""
    tvl_floor = C.STOCK_TVL_FLOOR if stock else C.MIN_TVL_USD
    out = []
    for p in pools:
        if p.get("project") != "uniswap-v3":
            continue
        if p.get("chain") not in C.SUPPORTED_CHAINS:
            continue
        if chain and p["chain"] != chain:
            continue
        tvl = float(p.get("tvlUsd") or 0)
        vol = float(p.get("volumeUsd1d") or 0)
        apy = float(p.get("apy") or 0)
        apy30 = float(p.get("apyMean30d") or 0)
        pct30 = p.get("apyPct30D")
        vol_floor = 1_000.0 if stock else C.MIN_VOL_24H_USD
        if tvl < tvl_floor or vol < vol_floor:
            continue
        if p.get("outlier") and not stock:
            continue
        if apy > C.MAX_APY or apy < 0:
            continue
        if pct30 is not None and float(pct30) < C.MIN_APY_PCT_30D:
            continue
        fee = C.fee_tier_from_meta(p.get("poolMeta"))
        tokens = p.get("underlyingTokens") or []
        if fee is None or len(tokens) != 2:
            continue
        sym_a, sym_b = _symbol_parts(p.get("symbol") or "")
        if not sym_a or not sym_b:
            continue
        is_stock = (bool(STOCK_RE.search(p.get("symbol") or ""))
                    or any(str(t).lower().startswith(C.STOCK_ADDRESS_PREFIX)
                           for t in tokens))
        if is_stock != stock:
            continue
        if stock and not ({sym_a.upper(), sym_b.upper()} & {"WETH", "USDC", "USDT"}):
            continue  # only quote tokenized equities against a real major
        fee_apr_v = analytics.fee_apr(fee, vol, tvl)
        prescore = (
            3.0 * min(fee_apr_v, 0.6) * 100
            + 1.2 * min(analytics.turnover(vol, tvl), 4.0)
            + 0.6 * _priority_bonus(sym_a, sym_b)
            + (2.0 if p.get("stablecoin") else 0.0)
            + min(tvl / 50_000_000.0, 1.0) * 2.0
            + min(apy, 60.0) / 30.0
        )
        out.append({
            "llama": p,
            "fee": fee,
            "chain": p["chain"],
            "tokens": [t.lower() for t in tokens],
            "sym_a": sym_a,
            "sym_b": sym_b,
            "is_stock": is_stock,
            "fee_apr": fee_apr_v,
            "prescore": prescore,
            "priority": _priority_bonus(sym_a, sym_b),
        })
    out.sort(key=lambda c: (-c["priority"], -c["prescore"]))
    return out


# ---------------------------------------------------------------- one position
def build_position(cand: dict, *, with_candles: bool = True) -> dict | None:
    """Derive the on-chain pool, verify it, fetch candles, compute the range."""
    llama = cand["llama"]
    chain = cand["chain"]
    chain_cfg = C.CHAINS[chain]
    t0, t1 = sorted(cand["tokens"])
    fee = cand["fee"]

    address = onchain.factory_pool(chain, t0, t1, fee)
    if not address:
        return None

    meta = sources.gecko_pool(chain_cfg["gecko"], address)
    if not meta:
        # GeckoTerminal has no candle series for this address -> cannot chart
        return None

    name = meta.get("name") or ""
    base_sym = name.split("/")[0].strip() or cand["sym_a"]
    quote_sym = (name.split("/")[1].strip().split(" ")[0]
                 if "/" in name else cand["sym_b"])
    # Price the leg a human would quote: the volatile side of a stable pair.
    base_stable = base_sym.upper() in C.STABLES
    quote_stable = quote_sym.upper() in C.STABLES
    base_native = base_sym.upper() in C.NATIVE_LIKE
    quote_native = quote_sym.upper() in C.NATIVE_LIKE
    if quote_stable and not base_stable:
        leg, price_sym, other_sym = "base", base_sym, quote_sym
    elif base_stable and not quote_stable:
        leg, price_sym, other_sym = "quote", quote_sym, base_sym
    elif base_native and not quote_native:
        # e.g. WETH/GOOGLC -> quote the equity token, not the wrapped native
        leg, price_sym, other_sym = "quote", quote_sym, base_sym
    else:
        leg, price_sym, other_sym = "base", base_sym, quote_sym

    candles = sources.gecko_ohlcv(chain_cfg["gecko"], address, limit=C.CANDLE_LOOKBACK,
                                  token=leg) if with_candles else []
    if with_candles and len(candles) < 30:
        return None

    verification = onchain.verify_pool(chain, t0, t1, fee, address)

    tvl = float(llama.get("tvlUsd") or 0)
    vol = float(llama.get("volumeUsd1d") or 0)
    apy = float(llama.get("apy") or 0)
    apy30 = float(llama.get("apyMean30d") or 0)
    price = candles[-1][4] if candles else float(meta.get("base_token_price_usd") or 0)
    sigma = analytics.apy_sigma(apy, apy30)
    rng = analytics.build_range(price, candles, sigma) if candles else {
        "price": price, "width_pct": 0.0, "half_width_pct": 0.0,
        "lower": 0.0, "upper": 0.0, "atr_pct_4h": 0.0,
        "atr_effective_pct": 0.0, "width_multiplier": 1.0,
        "apy_sigma": round(sigma, 2),
    }
    outlook_prob = analytics.outlook_probability(llama.get("predictions"))
    fee_apr_v = analytics.fee_apr(fee, vol, tvl)
    turnover_v = analytics.turnover(vol, tvl)
    score, parts = analytics.score_pool(
        fee_apr_value=fee_apr_v, tvl=tvl, turnover_value=turnover_v,
        apy=apy, apy_mean30d=apy30, outlook_prob=outlook_prob,
        atr_pct_4h=rng["atr_pct_4h"],
        verified=verification["status"] == onchain.VERIFIED,
    )

    base_sym = price_sym
    quote_sym = other_sym
    display = f"{base_sym} / {quote_sym}"

    pos_in_range = analytics.position_in_range(price, rng["lower"], rng["upper"])
    change_24h = analytics.price_change_24h(candles) if candles else 0.0
    pred = llama.get("predictions") or {}

    return {
        "id": f"{chain_cfg['gecko']}-{address.lower()}",
        "chain": chain,
        "network": chain_cfg["gecko"],
        "address": address.lower(),
        "llama_pool": llama.get("pool"),
        "project": llama.get("project"),
        "fee_tier": fee,
        "fee_label": C.fee_tier_label(fee),
        "symbol": llama.get("symbol"),
        "display": display,
        "base_symbol": base_sym,
        "quote_symbol": quote_sym,
        "category": "Tokenized stock" if cand["is_stock"] else "Crypto",
        "price": round(price, 6),
        "change_24h_pct": round(change_24h * 100, 2),
        "atr_pct_4h": round(rng["atr_pct_4h"] * 100, 2),
        "atr_pct_effective": round(rng["atr_effective_pct"] * 100, 2),
        "width_pct": round(rng["width_pct"] * 100, 2),
        "width_multiplier": rng["width_multiplier"],
        "apy_sigma": rng["apy_sigma"],
        "lower": round(rng["lower"], 6),
        "upper": round(rng["upper"], 6),
        "position_in_range": round(pos_in_range, 1),
        "tvl": round(tvl, 0),
        "volume_24h": round(vol, 0),
        "turnover": round(turnover_v, 3),
        "apy": round(apy, 2),
        "apy_mean30d": round(apy30, 2),
        "apy_pct_1d": llama.get("apyPct1D"),
        "apy_pct_7d": llama.get("apyPct7D"),
        "apy_pct_30d": llama.get("apyPct30D"),
        "outlook_class": pred.get("predictedClass"),
        "outlook_prob": round(outlook_prob * 100, 0),
        "outlook_bearish": analytics.is_bearish_outlook(
            llama.get("predictions")),
        "fee_apr": round(fee_apr_v * 100, 2),
        "score": score,
        "score_parts": parts,
        "verification": verification,
        "url": C.UNISWAP_POOL_URL.format(network=chain.lower(), address=address.lower()),
        "gecko_url": C.GECKO_POOL_URL.format(network=chain_cfg["gecko"],
                                            address=address.lower()),
        "candle_count": len(candles),
        # last 40 candles ride along so monitor/report need no extra API calls
        "candles": [[int(c[0])] + [round(x, 8) for x in c[1:]] for c in candles[-40:]],
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def select(*, limit_attempts: int = 30, chains: list[str] | None = None,
           min_positions: int = 8, max_positions: int = 16,
           with_stocks: bool = True, log=print) -> dict:
    """Run a full live scan and return {'positions': [...], 'skipped': [...]}."""
    pools = sources.fetch_llama_pools()
    chains = chains or list(C.SUPPORTED_CHAINS)
    majors: list[dict] = []
    for ch in chains:
        majors += prefilter(pools, chain=ch, stock=False)

    # de-duplicate candidates by (chain, sorted token pair, fee) keeping best
    seen = set()
    per_chain: dict[str, list[dict]] = {ch: [] for ch in chains}
    for c in majors:
        key = (c["chain"], tuple(sorted(c["tokens"])), c["fee"])
        if key in seen:
            continue
        seen.add(key)
        per_chain.setdefault(c["chain"], []).append(c)

    # interleave chains so the watchlist always covers both Ethereum and Base
    unique: list[dict] = []
    depth = max((len(v) for v in per_chain.values()), default=0)
    for i in range(depth):
        for ch in chains:
            if i < len(per_chain.get(ch, [])):
                unique.append(per_chain[ch][i])

    positions, skipped = [], []
    attempts = 0
    for cand in unique:
        if len(positions) >= max_positions or attempts >= limit_attempts:
            break
        attempts += 1
        llama = cand["llama"]
        label = f"{llama.get('symbol')} {llama.get('poolMeta')} [{cand['chain']}]"
        try:
            pos = build_position(cand)
        except Exception as exc:  # network hiccup - keep scanning
            log(f"  ! {label}: {type(exc).__name__}: {exc}")
            skipped.append({"pool": label, "reason": f"error: {exc}"})
            continue
        if not pos:
            log(f"  - skip {label}: no verified pool / no candle series")
            skipped.append({"pool": label, "reason": "no on-chain pool or no OHLCV"})
            continue
        if pos["verification"]["status"] == onchain.MISMATCH:
            log(f"  - skip {label}: CONTRACT MISMATCH")
            skipped.append({"pool": label, "reason": "contract mismatch"})
            continue
        log(f"  + {pos['display']} {pos['fee_label']} [{pos['chain']}] "
            f"score {pos['score']} tvl ${pos['tvl']:,.0f} "
            f"verified={pos['verification']['status']}")
        positions.append(pos)

    stocks = []
    if with_stocks:
        for cand in prefilter(pools, stock=True)[:4]:
            llama = cand["llama"]
            label = f"{llama.get('symbol')} {llama.get('poolMeta')} [{cand['chain']}]"
            try:
                pos = build_position(cand)
            except Exception as exc:
                log(f"  ! stock {label}: {type(exc).__name__}")
                continue
            if not pos or pos["verification"]["status"] == onchain.MISMATCH:
                skipped.append({"pool": label, "reason": "no on-chain pool / no OHLCV"})
                continue
            log(f"  + [stock] {pos['display']} {pos['fee_label']} [{pos['chain']}] "
                f"score {pos['score']} tvl ${pos['tvl']:,.0f}")
            stocks.append(pos)

    # final ordering: verified first, then score
    positions.sort(key=lambda p: (p["verification"]["status"] != onchain.VERIFIED,
                                  -p["score"]))
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": "defillama:yields.llama.fi/pools + geckoterminal v2 + json-rpc",
        "candidate_count": len(unique),
        "attempts": attempts,
        "positions": positions,
        "stocks": stocks,
        "skipped": skipped,
    }


def save_scan(result: dict) -> None:
    C.STATE_DIR.mkdir(parents=True, exist_ok=True)
    (C.STATE_DIR / "last_scan.json").write_text(json.dumps(result, indent=1))
    C.REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    (C.REPORTS_DIR / "scan-latest.md").write_text(render_scan_md(result))


def render_scan_md(result: dict) -> str:
    lines = [
        "# StarPool scan",
        "",
        f"Generated: {result['generated_at']}  ",
        f"Wallet: `{C.WALLET}`  ",
        f"Candidates evaluated: {result['candidate_count']} "
        f"(attempted {result['attempts']})",
        "",
        "| # | Pool | Fee | Chain | Price | Range | Score | LLama APY | Est fee APR | TVL | Contract | Verify |",
        "|---|------|-----|-------|-------|-------|-------|-----------|-------------|-----|----------|--------|",
    ]
    for i, p in enumerate(result["positions"], 1):
        lines.append(
            f"| {i} | {p['display']} | {p['fee_label']} | {p['chain']} | "
            f"{p['price']:,.4f} | {p['lower']:,.4f} - {p['upper']:,.4f} | "
            f"{p['score']} | {p['apy']:.2f}% | {p['fee_apr']:.2f}% | "
            f"${p['tvl']:,.0f} | `{p['address']}` | {p['verification']['status']} |"
        )
    if result["stocks"]:
        lines += ["", "## Tokenized stocks", "",
                  "| Pool | Fee | Chain | Price | Range | Score | APY | Est fee APR | TVL | Contract | Verify |",
                  "|------|-----|-------|-------|-------|-------|-----|-------------|-----|----------|--------|"]
        for p in result["stocks"]:
            lines.append(
                f"| {p['display']} | {p['fee_label']} | {p['chain']} | "
                f"{p['price']:,.4f} | {p['lower']:,.4f} - {p['upper']:,.4f} | "
                f"{p['score']} | {p['apy']:.2f}% | {p['fee_apr']:.2f}% | "
                f"${p['tvl']:,.0f} | `{p['address']}` | {p['verification']['status']} |")
    else:
        lines += ["", "## Tokenized stocks", "",
                  "No Uniswap v3 tokenized-stock pool on Ethereum/Base passed the "
                  "data + on-chain checks in this run."]
    if result["skipped"]:
        lines += ["", "## Skipped candidates", ""]
        for s in result["skipped"][:15]:
            lines.append(f"- {s['pool']} - {s['reason']}")
    lines += ["", "---", "", f"_{C.DISCLAIMER}_"]
    return "\n".join(lines) + "\n"
