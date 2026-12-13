"""State persistence: open ranges, dedupe buckets, alert log.

state/positions.json is the contract between cron runs. It is committed back to
the repository by .github/workflows/monitor.yml, so a 2h job can tell what
changed since the last one.
"""
from __future__ import annotations

import json
import time
from datetime import datetime, timezone

from . import config as C

VERSION = 1


def empty_state() -> dict:
    return {"version": VERSION, "updated_at": None, "positions": {}, "history": []}


def load_state() -> dict:
    C.STATE_DIR.mkdir(parents=True, exist_ok=True)
    if not C.STATE_FILE.exists():
        return empty_state()
    try:
        state = json.loads(C.STATE_FILE.read_text())
    except (ValueError, OSError):
        return empty_state()
    state.setdefault("positions", {})
    state.setdefault("history", [])
    state.setdefault("version", VERSION)
    return state


def save_state(state: dict, path=None) -> None:
    target = path or C.STATE_FILE
    target.parent.mkdir(parents=True, exist_ok=True)
    state["updated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    state["history"] = state.get("history", [])[-200:]
    target.write_text(json.dumps(state, indent=1) + "\n")


def bucket(ts: float | None = None) -> int:
    return int((ts or time.time()) // C.DEDUPE_BUCKET_SECONDS)


def record_alert(state: dict, pool_id: str, action: str, message_id=None,
                 caption: str = "", price: float | None = None) -> None:
    entry = state["positions"].setdefault(pool_id, {})
    entry["last_action"] = action
    entry["last_alert_ts"] = int(time.time())
    entry["last_alert_bucket"] = bucket()
    entry["last_message_id"] = message_id
    entry["alert_count"] = int(entry.get("alert_count", 0)) + 1
    if price is not None:
        entry["last_price"] = price
    state["history"].append({
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "pool": pool_id,
        "action": action,
        "message_id": message_id,
        "chars": len(caption),
    })


def dedupe_suppressed(state: dict, pool_id: str, breach: bool, force: bool = False) -> bool:
    """True when this alert must be skipped (one alert per pool per 2h bucket)."""
    if force or breach:
        return False
    entry = state["positions"].get(pool_id) or {}
    return entry.get("last_alert_bucket") == bucket()
