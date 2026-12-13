"""Unit tests for the strategy maths. Run: python3 tests/test_analytics.py"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from starpool import analytics, config as C, onchain  # noqa: E402


def candles_from_prices(prices: list[float]) -> list[list[float]]:
    out = []
    for i, p in enumerate(prices):
        out.append([1_700_000_000 + i * 14_400, p * 0.999, p * 1.01, p * 0.99, p, 1000.0])
    return out


def test_atr_matches_manual_calculation():
    cs = candles_from_prices([100, 102, 101, 105, 104, 106, 108, 107, 109, 110,
                              111, 110, 112, 113, 112])
    trs = []
    prev = cs[0][4]
    for c in cs[1:]:
        trs.append(max(c[2] - c[3], abs(c[2] - prev), abs(c[3] - prev)))
        prev = c[4]
    expected = sum(trs[-14:]) / 14
    assert math.isclose(analytics.atr(cs), expected, rel_tol=1e-9), "ATR mismatch"


def test_fee_apr_formula():
    # 0.05% fee, $19M volume on $55M TVL -> ~6.27%
    value = analytics.fee_apr(500, 18_955_468, 55_179_721)
    assert math.isclose(value * 100, 6.27, abs_tol=0.02), value


def test_range_width_clamped():
    flat = [[1_700_000_000 + i * 14_400, 100.0, 100.0, 100.0, 100.0, 10.0]
            for i in range(20)]                       # zero true range -> min width
    r = analytics.build_range(100.0, flat, sigma=0.0)
    assert math.isclose(r["width_pct"], C.MIN_WIDTH_PCT), r["width_pct"]

    wild = candles_from_prices([100, 200, 80, 190, 70, 210, 60, 220] * 3)
    r2 = analytics.build_range(100.0, wild, sigma=3.0)
    assert r2["width_pct"] <= C.MAX_WIDTH_PCT, r2["width_pct"]
    assert math.isclose(r2["lower"], 100 * (1 - r2["width_pct"] / 2), rel_tol=1e-9)


def test_position_in_range():
    assert analytics.position_in_range(50, 0, 100) == 50
    assert analytics.position_in_range(-10, 0, 100) == 0
    assert analytics.position_in_range(200, 0, 100) == 100


def test_decide_action_breach_and_edges():
    action, reasons = analytics.decide_action(
        opened=False, price=90, lower=100, upper=120, atr_now=0.01,
        atr_at_open=0.01, bearish=False)
    assert action == "RE-RANGE" and "below lower" in reasons[0]

    # 6% width, price 1% from the lower edge -> inside the 20%-of-width band
    action2, reasons2 = analytics.decide_action(
        opened=False, price=101.0, lower=100, upper=106, atr_now=0.01,
        atr_at_open=0.01, bearish=False)
    assert action2 == "RE-RANGE" and any("edge" in r for r in reasons2)

    action3, _ = analytics.decide_action(
        opened=False, price=103, lower=100, upper=106, atr_now=0.01,
        atr_at_open=0.01, bearish=False)
    assert action3 == "IN RANGE"

    action4, reasons4 = analytics.decide_action(
        opened=False, price=103, lower=100, upper=106, atr_now=0.03,
        atr_at_open=0.01, bearish=False)
    assert action4 == "RE-RANGE" and any("regime" in r for r in reasons4)

    action5, _ = analytics.decide_action(
        opened=False, price=103, lower=100, upper=106, atr_now=0.01,
        atr_at_open=0.01, bearish=True)
    assert action5 == "RE-RANGE"

    action6, _ = analytics.decide_action(
        opened=True, price=103, lower=100, upper=106, atr_now=0.01,
        atr_at_open=0.01, bearish=False)
    assert action6 == "NEW POSITION"


def test_score_bounds():
    hi, _ = analytics.score_pool(fee_apr_value=2.0, tvl=500_000_000, turnover_value=9,
                                 apy=10, apy_mean30d=10, outlook_prob=1.0,
                                 atr_pct_4h=0.0, verified=True)
    lo, _ = analytics.score_pool(fee_apr_value=0.0, tvl=1, turnover_value=0,
                                 apy=100, apy_mean30d=1, outlook_prob=0.0,
                                 atr_pct_4h=0.5, verified=False)
    assert 0 <= lo < 10 < 90 < hi <= 100, (lo, hi)


def test_fee_tier_parsing():
    assert C.fee_tier_from_meta("0.05%") == 500
    assert C.fee_tier_from_meta("0.3%") == 3000
    assert C.fee_tier_from_meta("1%") == 10000
    assert C.fee_tier_from_meta("0.01%") == 100
    assert C.fee_tier_from_meta(None) is None
    assert C.fee_tier_label(500) == "0.05%"
    assert C.fee_tier_label(10000) == "1%"


def test_get_pool_encoding():
    data = onchain.encode_get_pool("0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2",
                                   "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48", 500)
    assert data.startswith("0x1698ee82")
    assert len(data) == 10 + 64 * 3
    assert data[10:].endswith(format(500, "064x"))


def test_outlook_parsing():
    assert analytics.outlook_probability({"predictedClass": "Stable/Up",
                                          "predictedProbability": 0.63}) == 0.63
    assert math.isclose(analytics.outlook_probability(
        {"predictedClass": "Down", "predictedProbability": 0.7}), 0.3)
    assert analytics.is_bearish_outlook({"predictedClass": "Down",
                                         "predictedProbability": 0.6})
    assert not analytics.is_bearish_outlook({"predictedClass": "Stable/Up",
                                             "predictedProbability": 0.6})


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
