"""The monitoring loop: score the watchlist, decide, alert, persist."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from . import analytics, charts, config as C, onchain, scan, state, telegram


def _apply_breach_simulation(pos: dict) -> dict:
    """Force the price below the range so a RE-RANGE alert can be exercised."""
    import copy

    sim = copy.deepcopy(pos)
    sim["price"] = round(pos["lower"] * 0.96, 6)
    sim["change_24h_pct"] = round(pos["change_24h_pct"] - 5.0, 2)
    sim["position_in_range"] = 0.0
    sim["simulated"] = True
    return sim


def _match_force(flag: str | None, pos: dict, index: int) -> bool:
    if not flag:
        return False
    if flag in ("1", "all", "true", "yes"):
        return index == 0
    return (flag.lower() in pos["id"].lower()
            or flag.lower() in pos["display"].lower().replace(" ", "")
            or flag.lower() in pos["symbol"].lower())


def run(*, dry_run: bool = False, force_breach: str | None = None,
        limit: int | None = None, send: bool | None = None,
        scan_result: dict | None = None, log=print) -> dict:
    """One monitoring pass. Returns a structured run report."""
    send = (not dry_run) if send is None else (send and not dry_run)
    result = scan_result or scan.select(
        min_positions=C.TARGET_POSITIONS[0], max_positions=C.TARGET_POSITIONS[1],
        log=log)

    positions = result["positions"] + result.get("stocks", [])
    if limit:
        positions = positions[:limit]

    st = state.load_state()
    actions: list[dict] = []
    sent: list[dict] = []
    suppressed = 0

    for index, pos in enumerate(positions):
        if _match_force(force_breach, pos, index):
            pos = _apply_breach_simulation(pos)
            log(f"  ~ forced breach simulation on {pos['display']}")

        candles = pos.get("candles") or []
        sigma = analytics.apy_sigma(pos["apy"], pos["apy_mean30d"])
        new_range = analytics.build_range(pos["price"], candles, sigma) \
            if candles else {"lower": pos["lower"], "upper": pos["upper"],
                             "width_pct": pos["width_pct"] / 100,
                             "atr_pct_4h": pos["atr_pct_4h"] / 100,
                             "width_multiplier": pos["width_multiplier"],
                             "apy_sigma": pos["apy_sigma"]}

        entry = st["positions"].get(pos["id"])
        opened = entry is None

        if opened:
            action, reasons = "NEW POSITION", []
            old_range = None
        else:
            old_range = entry.get("range") or {"lower": pos["lower"], "upper": pos["upper"]}
            atr_at_open = entry.get("atr_at_open") or new_range["atr_pct_4h"]
            action, reasons = analytics.decide_action(
                opened=False,
                price=pos["price"],
                lower=old_range["lower"],
                upper=old_range["upper"],
                atr_now=new_range["atr_pct_4h"],
                atr_at_open=atr_at_open,
                bearish=bool(pos.get("outlook_bearish")),
            )

        breach = bool(old_range) and not analytics.distance_to_edges(
            pos["price"], old_range["lower"], old_range["upper"])["in_range"]

        # ---- the message describes the range we now recommend
        msg_pos = dict(pos)
        msg_pos["lower"] = round(new_range["lower"], 6)
        msg_pos["upper"] = round(new_range["upper"], 6)
        msg_pos["width_pct"] = round(new_range["width_pct"] * 100, 2)
        msg_pos["width_multiplier"] = new_range["width_multiplier"]
        msg_pos["apy_sigma"] = new_range["apy_sigma"]
        msg_pos["position_in_range"] = round(analytics.position_in_range(
            pos["price"], new_range["lower"], new_range["upper"]), 1)

        record = {
            "id": pos["id"], "pool": pos["display"], "chain": pos["chain"],
            "action": action, "reasons": reasons, "price": pos["price"],
            "old_range": old_range,
            "new_range": {"lower": msg_pos["lower"], "upper": msg_pos["upper"]},
            "breach": breach, "simulated": bool(pos.get("simulated")),
        }

        if action == "IN RANGE":
            entry = st["positions"].setdefault(pos["id"], {})
            entry.update({
                "pool": pos["display"], "chain": pos["chain"],
                "address": pos["address"], "last_checked": datetime.now(
                    timezone.utc).isoformat(timespec="seconds"),
                "last_price": pos["price"],
                "range": entry.get("range") or {
                    "lower": msg_pos["lower"], "upper": msg_pos["upper"],
                    "width_pct": msg_pos["width_pct"]},
                "atr_at_open": entry.get("atr_at_open") or new_range["atr_pct_4h"],
                "opened_at": entry.get("opened_at") or datetime.now(
                    timezone.utc).isoformat(timespec="seconds"),
                "status": "IN RANGE",
            })
            if entry.get("last_action") in (None, "IN RANGE") or entry.get("status") != "IN RANGE":
                entry["last_action"] = entry.get("last_action", "NEW POSITION")
            actions.append(record)
            log(f"  = {pos['display']}: IN RANGE ({msg_pos['position_in_range']:.0f}% of range)")
            continue

        if state.dedupe_suppressed(st, pos["id"], breach,
                                   force=bool(force_breach)):
            suppressed += 1
            record["suppressed"] = "duplicate within 2h bucket"
            actions.append(record)
            log(f"  . {pos['display']}: {action} suppressed (already alerted "
                f"in this 2h bucket)")
            continue

        caption = telegram.build_caption(msg_pos, action, reasons, old_range)
        chart_file = charts.chart_path(msg_pos)
        charts.plot_candles(candles, msg_pos, chart_file,
                            title_suffix="  [SIMULATED BREACH]"
                            if pos.get("simulated") else "")

        record["caption"] = caption
        record["chart"] = str(chart_file)
        record["caption_chars"] = len(caption)

        if send:
            try:
                tg = telegram.send_photo(chart_file, caption)
                record["message_id"] = telegram.result_message_id(tg)
                sent.append(record)
                telegram.save_caption(
                    f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-"
                    f"{pos['chain'].lower()}-{pos['base_symbol'].lower()}-"
                    f"{action.lower().replace(' ', '-')}",
                    caption,
                    {"message_id": record.get("message_id"),
                     "chart": str(chart_file), "pool": pos["address"]},
                )
                log(f"  > {pos['display']}: {action} sent "
                    f"(message_id {record.get('message_id')})")
            except telegram.TelegramError as exc:
                record["error"] = str(exc)
                log(f"  ! {pos['display']}: telegram failed - {exc}")
        else:
            log(f"  > {pos['display']}: {action} (dry-run, not sent)")

        entry = st["positions"].setdefault(pos["id"], {})
        entry.update({
            "pool": pos["display"], "chain": pos["chain"],
            "address": pos["address"],
            "range": {"lower": msg_pos["lower"], "upper": msg_pos["upper"],
                      "width_pct": msg_pos["width_pct"]},
            "atr_at_open": new_range["atr_pct_4h"],
            "opened_at": entry.get("opened_at") or datetime.now(
                timezone.utc).isoformat(timespec="seconds"),
            "last_recheck_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "status": action,
        })
        if send and "message_id" in record:
            state.record_alert(st, pos["id"], action,
                               record.get("message_id"), caption, pos["price"])
        actions.append(record)

    summary = {
        "run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "positions_checked": len(positions),
        "new_positions": sum(1 for a in actions if a["action"] == "NEW POSITION"),
        "reranges": sum(1 for a in actions if a["action"] == "RE-RANGE"),
        "in_range": sum(1 for a in actions if a["action"] == "IN RANGE"),
        "suppressed": suppressed,
        "alerts_sent": len(sent),
        "dry_run": dry_run or not send,
        "actions": actions,
        "sent_message_ids": [s.get("message_id") for s in sent],
        "scan_generated_at": result.get("generated_at"),
    }
    if send:
        state.save_state(st)

    write_monitor_report(summary, result)
    return summary


def write_monitor_report(summary: dict, result: dict | None = None) -> Path:
    C.REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    lines = [
        "# StarPool monitor run",
        "",
        f"- Run at: {summary['run_at']}",
        f"- Positions checked: {summary['positions_checked']}",
        f"- NEW POSITION: {summary['new_positions']}",
        f"- RE-RANGE: {summary['reranges']}",
        f"- IN RANGE (silent): {summary['in_range']}",
        f"- Suppressed by 2h dedupe: {summary['suppressed']}",
        f"- Alerts sent: {summary['alerts_sent']}"
        + (" (dry-run)" if summary["dry_run"] else ""),
        "",
        "| Pool | Chain | Action | Price | Old range | New range | Message id |",
        "|------|-------|--------|-------|-----------|-----------|------------|",
    ]
    for a in summary["actions"]:
        old = (f"{a['old_range']['lower']:,.4g} - {a['old_range']['upper']:,.4g}"
               if a.get("old_range") else "-")
        new = f"{a['new_range']['lower']:,.4g} - {a['new_range']['upper']:,.4g}"
        lines.append(
            f"| {a['pool']} | {a['chain']} | {a['action']}"
            + (" (simulated)" if a.get("simulated") else "")
            + f" | {a['price']:,.4g} | {old} | {new} | {a.get('message_id') or '-'} |")
    reasons = [a for a in summary["actions"] if a.get("reasons")]
    if reasons:
        lines += ["", "## Why each action fired", ""]
        for a in reasons:
            lines.append(f"- **{a['pool']}** - {'; '.join(a['reasons'])}")
    lines += ["", "---", "", f"_{C.DISCLAIMER}_"]
    path = C.REPORTS_DIR / "monitor-latest.md"
    path.write_text("\n".join(lines) + "\n")
    (C.STATE_DIR / "last_monitor.json").write_text(json.dumps(summary, indent=1))
    return path
