"""Daily report: markdown + summary chart, delivered to Telegram."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from . import analytics, charts, config as C, scan, state, telegram


def _status_for(pos: dict, st: dict) -> tuple[str, str]:
    entry = (st.get("positions") or {}).get(pos["id"]) or {}
    rng = entry.get("range")
    lower = rng["lower"] if rng else pos["lower"]
    upper = rng["upper"] if rng else pos["upper"]
    dist = analytics.distance_to_edges(pos["price"], lower, upper)
    if not dist["in_range"]:
        side = "BELOW RANGE" if pos["price"] < lower else "ABOVE RANGE"
        return side, f"{pos['price']:,.4g} outside {lower:,.4g}-{upper:,.4g}"
    edge_band = C.RANGE_EDGE_FRACTION * dist["width_pct"]
    if min(dist["down_pct"], dist["up_pct"]) <= edge_band:
        return "NEAR EDGE", (f"{min(dist['down_pct'], dist['up_pct']):.2%} from "
                             f"{'lower' if dist['down_pct'] < dist['up_pct'] else 'upper'} edge")
    return "IN RANGE", f"{analytics.position_in_range(pos['price'], lower, upper):.0f}% of range"


def build_markdown(result: dict, st: dict, today: str) -> str:
    positions = result["positions"]
    stocks = result.get("stocks") or []
    verified = sum(1 for p in positions if p["verification"]["status"] == "VERIFIED")
    avg_score = sum(p["score"] for p in positions) / len(positions) if positions else 0
    best = max(positions, key=lambda p: p["score"]) if positions else None

    lines = [
        f"# StarPool daily report - {today}",
        "",
        f"Wallet: `{C.WALLET}`  ",
        f"Generated: {result['generated_at']}  ",
        f"Sources: DeFiLlama `/pools` + GeckoTerminal v2 OHLCV + Ethereum/Base JSON-RPC  ",
        f"Chains: Ethereum, Base (Uniswap v3)",
        "",
        "## Summary",
        "",
        f"- Positions tracked: **{len(positions)}** (+{len(stocks)} tokenized-stock pools)",
        f"- On-chain verified: **{verified}/{len(positions)}**",
        f"- Average pool score: **{avg_score:.1f}/100**",
        f"- Best pool: **{best['display']} {best['fee_label']}** "
        f"({best['chain']}, score {best['score']})" if best else "- No pools",
        "",
        "## Positions",
        "",
        "| # | Pool | Fee | Chain | Price | Recommended range | Score | LLama APY | Est fee APR | TVL | Status | Contract | Verify |",
        "|---|------|-----|-------|-------|-------------------|-------|-----------|-------------|-----|--------|----------|--------|",
    ]
    for i, p in enumerate(positions, 1):
        status, _ = _status_for(p, st)
        lines.append(
            f"| {i} | {p['display']} | {p['fee_label']} | {p['chain']} | "
            f"{p['price']:,.4f} | {p['lower']:,.4f} - {p['upper']:,.4f} | {p['score']} | "
            f"{p['apy']:.2f}% | {p['fee_apr']:.2f}% | ${p['tvl']:,.0f} | {status} | "
            f"`{p['address']}` | {p['verification']['status']} |")

    if stocks:
        lines += ["", "## Tokenized stock pools (Uniswap v3, Ethereum/Base)", "",
                  "| Pool | Fee | Chain | Price | Range | Score | APY | TVL | Contract | Verify |",
                  "|------|-----|-------|-------|-------|-------|-----|-----|----------|--------|"]
        for p in stocks:
            lines.append(
                f"| {p['display']} | {p['fee_label']} | {p['chain']} | {p['price']:,.4f} | "
                f"{p['lower']:,.4f} - {p['upper']:,.4f} | {p['score']} | {p['apy']:.2f}% | "
                f"${p['tvl']:,.0f} | `{p['address']}` | {p['verification']['status']} |")
        lines += ["", "Tokenized equities (Coinbase `c` tokens on Base, xStocks-style "
                  "tokens elsewhere) trade in tiny v3 pools - $50k-$250k TVL - so "
                  "slippage and LP risk dominate. They are listed for information, not "
                  "recommended at size."]
    else:
        lines += ["", "## Tokenized stock pools", "",
                  "No tokenized-stock Uniswap v3 pool on Ethereum or Base passed the "
                  "liquidity + candle + on-chain checks in this run."]

    lines += ["", "## Per-position notes", ""]
    for p in positions:
        status, why = _status_for(p, st)
        entry = (st.get("positions") or {}).get(p["id"]) or {}
        lines.append(
            f"- **{p['display']} {p['fee_label']}** ({p['chain']}) - {status} ({why}); "
            f"24h {p['change_24h_pct']:+.2f}%, 4h ATR {p['atr_pct_4h']:.2f}%, "
            f"width {p['width_pct']:.2f}%, last alert "
            f"{entry.get('last_action', 'never')}.")
    lines += [
        "",
        "## Method",
        "",
        "- **Range**: symmetric around spot, half-width = ATR(14) on 4h candles scaled to "
        "a 48h horizon (`ATR% x sqrt(12) x 1.2`), multiplied by `1 + 0.25 x APY sigma`, "
        "clamped to 2%-25%.",
        "- **Est. fee APR** = `fee_tier x (volume24h / TVL) x 365`. Optimistic: it assumes "
        "you capture the pool-average fee share and that volume and in-range time hold. "
        "Real yield is lower whenever price leaves the range.",
        "- **Score (0-100)**: fee APR 15, TVL depth 15, volume/TVL turnover 15, APY "
        "stability 15, DeFiLlama outlook 15, ATR penalty 15, on-chain verification 10.",
        "- **Contract check**: `Factory.getPool(token0, token1, fee)` on the canonical "
        "Uniswap v3 factory must equal the address used for data, and the pool's own "
        "`token0()/token1()/fee()/factory()` must agree. MISMATCH means a fake pool.",
        "",
        "---",
        "",
        f"_{C.DISCLAIMER}_",
    ]
    return "\n".join(lines) + "\n"


def run(*, send: bool = False, scan_result: dict | None = None,
        log=print) -> dict:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    result = scan_result or scan.select(
        min_positions=C.TARGET_POSITIONS[0], max_positions=C.TARGET_POSITIONS[1],
        log=log)
    st = state.load_state()
    md = build_markdown(result, st, today)

    C.REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    md_path = C.REPORTS_DIR / f"{today}.md"
    md_path.write_text(md)

    rows = result["positions"] + (result.get("stocks") or [])
    chart_file = C.CHART_DIR / f"daily-{today}.png"
    charts.plot_summary(rows, chart_file, when=today)

    out = {"date": today, "markdown": str(md_path), "chart": str(chart_file),
           "positions": len(result["positions"]), "sent": []}

    if send:
        caption = (
            f"<b>StarPool daily report - {today}</b>\n"
            f"{len(result['positions'])} Uniswap v3 positions on Ethereum + Base\n"
            f"Verified on-chain: "
            f"{sum(1 for p in result['positions'] if p['verification']['status'] == 'VERIFIED')}"
            f"/{len(result['positions'])} | avg score "
            f"{(sum(p['score'] for p in result['positions']) / max(len(result['positions']), 1)):.1f}\n"
            f"Full markdown attached."
        )
        try:
            photo = telegram.send_photo(chart_file, caption[:C.CAPTION_LIMIT])
            out["sent"].append({"kind": "photo",
                                "message_id": telegram.result_message_id(photo)})
            doc = telegram.send_document(md_path, f"StarPool {today}.md")
            out["sent"].append({"kind": "document",
                                "message_id": telegram.result_message_id(doc)})
            telegram.save_caption(f"{today}-daily-report", caption,
                                  {"photo": out["sent"][0]["message_id"],
                                   "document": out["sent"][1]["message_id"]})
            log(f"  > daily report sent: photo id {out['sent'][0]['message_id']}, "
                f"document id {out['sent'][1]['message_id']}")
        except telegram.TelegramError as exc:
            out["error"] = str(exc)
            log(f"  ! daily report send failed: {exc}")

    out["summary"] = {
        "positions": [{"pool": p["display"], "score": p["score"],
                       "fee_apr": p["fee_apr"], "apy": p["apy"]}
                      for p in result["positions"]],
    }
    (C.STATE_DIR / "last_report.json").write_text(json.dumps(out, indent=1))
    return out
