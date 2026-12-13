"""Delivery-safety tests: 429 retry_after handling + per-run alert cap/deferral.

Run: python3 tests/test_telegram.py
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from starpool import config as C, monitor, state, telegram  # noqa: E402


class _FakeResponse:
    def __init__(self, status_code: int, payload: dict):
        self.status_code = status_code
        self._payload = payload

    def json(self) -> dict:
        return self._payload


def test_429_retry_after_is_honoured_and_succeeds():
    """First call returns HTTP 429 retry_after=2; the retry must wait and win."""
    calls = {"n": 0}
    sleeps: list[float] = []

    def fake_post(url, data=None, files=None, timeout=None):
        calls["n"] += 1
        if calls["n"] == 1:
            return _FakeResponse(429, {
                "ok": False,
                "error_code": 429,
                "description": "Too Many Requests: retry after 2",
                "parameters": {"retry_after": 2},
            })
        return _FakeResponse(200, {
            "ok": True,
            "result": {"message_id": 4242,
                       "chat": {"id": 5968693026}},
        })

    def fake_sleep(seconds):
        sleeps.append(seconds)

    tmp = Path(tempfile.mkdtemp()) / "chart.png"
    tmp.write_bytes(b"\x89PNG\r\n\x1a\nfake")

    with mock.patch.object(telegram.requests, "post", side_effect=fake_post), \
            mock.patch.object(telegram.time, "sleep", side_effect=fake_sleep), \
            mock.patch.object(telegram, "_throttle", lambda: None), \
            mock.patch.object(telegram, "token", lambda: "test-token"), \
            mock.patch.object(telegram, "chat_id", lambda: "5968693026"):
        result = telegram.send_photo(tmp, "hello")

    assert result["message_id"] == 4242, result
    assert calls["n"] == 2, f"expected 2 attempts, got {calls['n']}"
    retry_sleeps = [s for s in sleeps if s >= 2.0]
    assert retry_sleeps, f"expected a >=2s wait, sleeps={sleeps}"
    assert retry_sleeps[0] >= 2.0, retry_sleeps


def test_429_gives_up_after_bounded_attempts():
    """A permanent 429 raises after SEND_MAX_ATTEMPTS, never loops forever."""
    calls = {"n": 0}

    def fake_post(url, data=None, files=None, timeout=None):
        calls["n"] += 1
        return _FakeResponse(429, {
            "ok": False, "error_code": 429,
            "description": "Too Many Requests",
            "parameters": {"retry_after": 1},
        })

    with mock.patch.object(telegram.requests, "post", side_effect=fake_post), \
            mock.patch.object(telegram.time, "sleep", lambda *_: None), \
            mock.patch.object(telegram, "_throttle", lambda: None), \
            mock.patch.object(telegram, "token", lambda: "test-token"):
        try:
            telegram.send_message("hello", target="5968693026")
        except telegram.TelegramRateLimited:
            pass
        else:
            raise AssertionError("expected TelegramRateLimited")

    assert calls["n"] == C.SEND_MAX_ATTEMPTS, calls["n"]


def _fake_position(i: int) -> dict:
    price = 100.0 + i
    return {
        "id": f"test-pool-{i}", "display": f"TEST{i} / USDC",
        "chain": "Base", "address": f"0x{i:040x}", "ppool": "uniswap-v3",
        "symbol": f"TEST{i}/USDC", "base_symbol": f"TEST{i}",
        "quote_symbol": "USDC", "category": "Crypto",
        "fee_label": "0.3%", "fee_tier": 3000, "project": "uniswap-v3",
        "price": price, "change_24h_pct": 1.0, "atr_pct_4h": 2.0,
        "atr_pct_effective": 2.0, "width_pct": 8.0, "width_multiplier": 1.0,
        "apy_sigma": 0.2, "lower": price * 0.96, "upper": price * 1.04,
        "position_in_range": 50.0, "tvl": 5_000_000, "volume_24h": 1_000_000,
        "turnover": 0.2, "apy": 12.0, "apy_mean30d": 11.0,
        "outlook_class": "Stable/Up", "outlook_prob": 60.0,
        "outlook_bearish": False, "fee_apr": 25.0, "score": 90 - i,
        "score_parts": {}, "verification": {"status": "VERIFIED"},
        "url": "https://example.invalid", "gecko_url": "https://example.invalid",
        "candle_count": 40,
        "candles": [[1_700_000_000 + j * 14_400, price, price * 1.01,
                     price * 0.99, price, 1000.0] for j in range(40)],
        "created_at": "2026-01-01T00:00:00+00:00",
    }


def test_cold_start_cap_defers_and_next_run_continues_without_duplicates():
    """Cold start: only cap alerts sent, ALL positions written pending; next
    run resumes the deferred ones and never re-sends the already-sent ones."""
    tmp = Path(tempfile.mkdtemp())
    state_file = tmp / "positions.json"
    sent_pools: list[str] = []

    def fake_send(chart_file, caption, target=None):
        # caption starts with the action; the pool name is in the display line
        sent_pools.append(caption)
        return {"message_id": 1000 + len(sent_pools)}

    positions = [_fake_position(i) for i in range(15)]
    scan_result = {"positions": positions, "stocks": [],
                   "generated_at": "2026-01-01T00:00:00+00:00"}

    with mock.patch.object(C, "MAX_ALERTS_PER_RUN", 5), \
            mock.patch.object(C, "STATE_FILE", state_file), \
            mock.patch.object(C, "STATE_DIR", tmp), \
            mock.patch.object(C, "REPORTS_DIR", tmp / "reports"), \
            mock.patch.object(telegram, "send_photo", side_effect=fake_send), \
            mock.patch.object(telegram, "save_caption", lambda *a, **k: None), \
            mock.patch.object(monitor.charts, "plot_candles", lambda *a, **k: None), \
            mock.patch.object(monitor.charts, "chart_path",
                              lambda pos: tmp / "chart.png"):
        first = monitor.run(scan_result=scan_result, log=lambda *_: None)

        assert first["alerts_sent"] == 5, first["alerts_sent"]
        assert first["alerts_deferred"] == 10, first["alerts_deferred"]
        saved = state.load_state()
        assert len(saved["positions"]) == 15, len(saved["positions"])
        # every position is present; the 10 deferred are pending with ts=0/bucket=-1
        pending = [p for p in saved["positions"].values() if p.get("pending_alert")]
        assert len(pending) == 10, len(pending)
        for p in pending:
            assert p["last_alert_ts"] == 0, p["last_alert_ts"]
            assert p["last_alert_bucket"] == -1, p["last_alert_bucket"]
            assert p["status"] == "NEW POSITION", p["status"]

        # second run: the 10 deferred get sent (cap 5 again -> 5 sent, 5 stay)
        second = monitor.run(scan_result=scan_result, log=lambda *_: None)
        assert second["alerts_sent"] == 5, second["alerts_sent"]
        # none of the already-sent pools were resent in this run
        second_ids = [a["id"] for a in second["actions"] if a.get("message_id")]
        assert len(second_ids) == len(set(second_ids)), "duplicate pool send"

        # third run: remaining 5 deferred become eligible
        third = monitor.run(scan_result=scan_result, log=lambda *_: None)
        assert third["alerts_sent"] == 5, third["alerts_sent"]

        # fourth run: everything already alerted within the bucket -> 0 sends
        fourth = monitor.run(scan_result=scan_result, log=lambda *_: None)
        assert fourth["alerts_sent"] == 0, fourth["alerts_sent"]

    total_sends = len(sent_pools)
    assert total_sends == 15, total_sends


if __name__ == "__main__":
    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS {name}")
            except AssertionError as exc:
                failures += 1
                print(f"FAIL {name}: {exc}")
    print(f"\n{'all tests passed' if not failures else f'{failures} failed'}")
    sys.exit(1 if failures else 0)
