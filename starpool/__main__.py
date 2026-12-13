"""StarPool CLI - python3 -m starpool <command>."""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from . import (analytics, charts, config as C, monitor, onchain, report,
               scan, sources, state, telegram, verify)


def _print_table(result: dict) -> None:
    print(f"\n{'Pool':<22} {'Fee':>6} {'Chain':<8} {'Price':>12} "
          f"{'Range':>27} {'Score':>5} {'APY':>7} {'fAPR':>6} {'TVL':>13} {'Verify':<10}")
    print("-" * 122)
    for p in result["positions"]:
        rng = f"{p['lower']:,.4f} - {p['upper']:,.4f}"
        print(f"{p['display']:<22} {p['fee_label']:>6} {p['chain']:<8} "
              f"{p['price']:>12,.4f} {rng:>27} {p['score']:>5} "
              f"{p['apy']:>6.2f}% {p['fee_apr']:>5.2f}% ${p['tvl']:>12,.0f} "
              f"{p['verification']['status']:<10}")
    if result.get("stocks"):
        print("\nTokenized stocks:")
        for p in result["stocks"]:
            print(f"  {p['display']:<22} {p['fee_label']:>6} {p['chain']:<8} "
                  f"{p['price']:>12,.4f} ${p['tvl']:>12,.0f} score {p['score']} "
                  f"{p['verification']['status']}")


def cmd_scan(args) -> int:
    print("Scanning DeFiLlama + GeckoTerminal + on-chain factories ...")
    result = scan.select(limit_attempts=args.attempts,
                         max_positions=args.max,
                         with_stocks=not args.no_stocks)
    scan.save_scan(result)
    _print_table(result)
    print(f"\nSaved: state/last_scan.json, reports/scan-latest.md")
    print(f"Positions: {len(result['positions'])} "
          f"(stocks: {len(result['stocks'])}, skipped: {len(result['skipped'])})")
    return 0 if len(result["positions"]) >= 6 else 1


def cmd_monitor(args) -> int:
    scan_result = None
    if args.scan_file:
        path = Path(args.scan_file)
        if not path.exists():
            print(f"No scan at {path}; run `python3 -m starpool scan` first.")
            return 1
        scan_result = json.loads(path.read_text())
        print(f"Using cached scan {path} (generated {scan_result.get('generated_at')})")
    summary = monitor.run(dry_run=args.dry_run,
                          force_breach=args.force_breach,
                          limit=args.limit,
                          scan_result=scan_result,
                          send=None if not args.no_send else False)
    print(f"\nChecked {summary['positions_checked']} positions: "
          f"{summary['new_positions']} new, {summary['reranges']} re-range, "
          f"{summary['in_range']} in range, {summary['suppressed']} suppressed, "
          f"{summary['alerts_sent']} sent, "
          f"{summary.get('alerts_deferred', 0)} deferred (cap "
          f"{summary.get('max_alerts_per_run')}).")
    if summary["sent_message_ids"]:
        print("message_ids:", summary["sent_message_ids"])
    if summary.get("failed_pools"):
        print(f"failed pools ({len(summary['failed_pools'])}):",
              [f["pool"] for f in summary["failed_pools"]])
    print("Report: reports/monitor-latest.md")
    # non-zero only when every pool failed (total outage, not one bad pool)
    if summary["positions_checked"] and len(summary["failed_pools"]) >= summary["positions_checked"]:
        print("ERROR: every pool failed in this run")
        return 1
    return 0


def cmd_report(args) -> int:
    scan_result = None
    if args.scan_file:
        path = Path(args.scan_file)
        if not path.exists():
            print(f"No scan at {path}; run `python3 -m starpool scan` first.")
            return 1
        scan_result = json.loads(path.read_text())
    out = report.run(send=not args.no_send, scan_result=scan_result)
    print(f"\nReport: {out['markdown']}\nChart: {out['chart']}")
    if out.get("error"):
        print(f"Telegram: {out['error']}")
    elif out["sent"]:
        print("Sent message ids:", [s["message_id"] for s in out["sent"]])
    return 0


def cmd_verify(args) -> int:
    payload = verify.run()
    s = payload["summary"]
    print(f"\n{s['verified']} verified / {s['mismatch']} mismatch / "
          f"{s['unverified']} unverified of {s['total']}")
    print(f"Report: {payload['report']}")
    return 0 if s["mismatch"] == 0 else 2


def cmd_send_test(args) -> int:
    """One real NEW POSITION alert, with chart + caption, printed in full."""
    if not telegram.configured():
        print("Refusing: TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID must both be set.")
        return 1
    print("Building a live position for the send test ...")
    result = scan.select(max_positions=args.max, limit_attempts=8,
                         with_stocks=False)
    if not result["positions"]:
        print("No positions found - cannot send test.")
        return 1
    pos = result["positions"][0]
    pos = dict(pos)
    candles = pos.get("candles") or []
    caption = telegram.build_caption(pos, "NEW POSITION", [])
    chart_file = C.CHART_DIR / f"test-{pos['chain'].lower()}-{pos['base_symbol'].lower()}.png"
    charts.plot_candles(candles, pos, chart_file)
    telegram.save_caption(
        f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-send-test",
        caption, {"chart": str(chart_file), "pool": pos["address"]})
    res = telegram.send_photo(chart_file, caption)
    print(f"\nmessage_id: {res.get('message_id')}")
    print(f"chat_id: {res.get('chat', {}).get('id')}")
    print(f"chart: {chart_file} ({chart_file.stat().st_size} bytes)")
    print(f"caption ({len(caption)} chars):\n---\n{caption}\n---")
    return 0


def cmd_doctor(args) -> int:
    checks = []

    def add(name, ok, detail=""):
        checks.append((name, ok, detail))

    add("TELEGRAM_BOT_TOKEN", bool(telegram.token()),
        "set" if telegram.token() else "MISSING")
    add("TELEGRAM_CHAT_ID", bool(telegram.chat_id()),
        telegram.chat_id() or "MISSING - pass the numeric chat id")
    try:
        pools = sources.fetch_llama_pools()
        add("DeFiLlama /pools", len(pools) > 1000, f"{len(pools)} pools")
    except sources.SourceError as exc:
        add("DeFiLlama /pools", False, str(exc)[:120])

    for chain, cfg in C.CHAINS.items():
        try:
            derived = onchain.factory_pool(chain,
                                          "0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2"
                                          if chain == "Ethereum" else
                                          "0x4200000000000000000000000000000000000006",
                                          "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
                                          if chain == "Ethereum" else
                                          "0x833589fcd6edb6e08f4c7c32d4f71b54bda02913",
                                          500 if chain == "Ethereum" else 3000)
            add(f"RPC {chain}", bool(derived), derived or "factory call failed")
        except Exception as exc:  # noqa: BLE001
            add(f"RPC {chain}", False, str(exc)[:120])
        try:
            meta = sources.gecko_pool(cfg["gecko"], derived) if derived else None
            add(f"GeckoTerminal {cfg['gecko']}", meta is not None,
                (meta or {}).get("name", "no pool"))
        except sources.SourceError as exc:
            add(f"GeckoTerminal {cfg['gecko']}", False, str(exc)[:120])

    add("state file", True, str(C.STATE_FILE))
    add("charts dir", True, str(C.CHART_DIR))
    print("\nStarPool doctor")
    print("=" * 70)
    for name, ok, detail in checks:
        print(f"{'OK  ' if ok else 'FAIL'} {name:<24} {detail}")
    failures = [c for c in checks if not c[1]]
    print("=" * 70)
    print(f"{len(checks) - len(failures)}/{len(checks)} checks passed")
    return 0 if not failures else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="starpool",
                                     description="Uniswap v3 LP range advisor + Telegram alerts")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("scan", help="discover pools and build position ranges")
    p.add_argument("--max", type=int, default=C.TARGET_POSITIONS[1])
    p.add_argument("--attempts", type=int, default=30)
    p.add_argument("--no-stocks", action="store_true")
    p.set_defaults(func=cmd_scan)

    p = sub.add_parser("monitor", help="check ranges and send Telegram alerts")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--no-send", action="store_true")
    p.add_argument("--limit", type=int, default=None)
    p.add_argument("--force-breach", nargs="?", const="1", default=None,
                   metavar="POOL",
                   help="simulate a price break below the range (1 = first pool)")
    p.add_argument("--scan-file", default=None,
                   help="reuse a saved scan JSON instead of hitting the APIs")
    p.set_defaults(func=cmd_monitor)

    p = sub.add_parser("report", help="daily markdown + summary chart")
    p.add_argument("--no-send", action="store_true")
    p.add_argument("--scan-file", default=None,
                   help="reuse a saved scan JSON instead of hitting the APIs")
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("verify", help="on-chain verification report")
    p.set_defaults(func=cmd_verify)

    p = sub.add_parser("send-test", help="send one real Telegram alert")
    p.add_argument("--max", type=int, default=4)
    p.set_defaults(func=cmd_send_test)

    p = sub.add_parser("doctor", help="environment + data source checks")
    p.set_defaults(func=cmd_doctor)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
