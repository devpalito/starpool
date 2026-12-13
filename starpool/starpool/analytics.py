"""Strategy maths: ATR, range construction, fee APR, scoring, action detection.

All formulas are written out here so the README can quote them exactly.
"""
from __future__ import annotations

import math
import statistics
from typing import Iterable

from . import config as C


# ---------------------------------------------------------------- candles
def atr(candles: list[list[float]], period: int = C.ATR_PERIOD) -> float:
    """Wilder-free simple ATR in absolute price terms (mean true range)."""
    if len(candles) < 2:
        return 0.0
    trs = []
    prev_close = candles[0][4]
    for c in candles[1:]:
        _, o, h, l, close = c[0], c[1], c[2], c[3], c[4]
        tr = max(h - l, abs(h - prev_close), abs(l - prev_close))
        trs.append(tr)
        prev_close = close
    window = trs[-period:] if len(trs) >= period else trs
    return sum(window) / len(window) if window else 0.0


def atr_pct(candles: list[list[float]], period: int = C.ATR_PERIOD) -> float:
    price = candles[-1][4] if candles else 0.0
    if price <= 0:
        return 0.0
    return atr(candles, period) / price


def price_change_24h(candles: list[list[float]]) -> float:
    """Percent change over the last 6 x 4h candles (24h), as a fraction."""
    if len(candles) < 7:
        return 0.0
    old = candles[-7][4]
    new = candles[-1][4]
    return (new / old - 1.0) if old > 0 else 0.0


# ---------------------------------------------------------------- ranges
def apy_sigma(apy: float | None, apy_mean30d: float | None) -> float:
    """Dispersion of current APY against its 30d mean, clipped to [0, 3].

    sigma = |apy - apy_mean30d| / max(apy_mean30d, 1)
    """
    if apy is None or apy_mean30d is None:
        return 0.0
    return min(abs(apy - apy_mean30d) / max(apy_mean30d, 1.0), 3.0)


def width_multiplier(sigma: float) -> float:
    return round(1.0 + C.APY_SIGMA_WEIGHT * sigma, 2)


def effective_atr_pct(candles: list[list[float]]) -> float:
    """4h ATR% scaled to a 48h horizon with the sqrt-of-time rule.

    atr_h = atr_4h * sqrt(48h / 4h) = atr_4h * sqrt(12)
    """
    return atr_pct(candles) * math.sqrt(12)


def build_range(price: float, candles: list[list[float]],
                sigma: float) -> dict:
    """Symmetric range around spot, width driven by ATR and APY dispersion."""
    raw = C.ATR_MULT * effective_atr_pct(candles)
    mult = width_multiplier(sigma)
    width = raw * mult
    width = max(C.MIN_WIDTH_PCT, min(C.MAX_WIDTH_PCT, width))
    return {
        "price": price,
        "width_pct": width,
        "half_width_pct": width / 2.0,
        "lower": price * (1 - width / 2.0),
        "upper": price * (1 + width / 2.0),
        "atr_pct_4h": atr_pct(candles),
        "atr_effective_pct": raw,
        "width_multiplier": mult,
        "apy_sigma": round(sigma, 2),
    }


def position_in_range(price: float, lower: float, upper: float) -> float:
    """0% = at/below lower edge, 100% = at/above upper edge."""
    if upper <= lower:
        return 50.0
    return max(0.0, min(100.0, (price - lower) / (upper - lower) * 100.0))


def distance_to_edges(price: float, lower: float, upper: float) -> dict:
    """Distance to each edge in % of price, plus the range width in %."""
    width_pct = (upper - lower) / price if price else 0.0
    return {
        "down_pct": (price - lower) / price if price else 0.0,
        "up_pct": (upper - price) / price if price else 0.0,
        "width_pct": width_pct,
        "in_range": lower <= price <= upper,
    }


# ---------------------------------------------------------------- economics
def fee_apr(fee_tier: int, volume24h: float, tvl: float) -> float:
    """Naive fee APR.

    fee_apr = (fee_tier / 1e6) * (volume24h / tvl) * 365

    Optimistic: assumes our liquidity earns the pool-average share, that the
    watched pool is the only venue, and that volume stays constant.  It also
    ignores that concentrated ranges only earn fees while price is inside.
    """
    if not tvl or tvl <= 0:
        return 0.0
    return (fee_tier / 1_000_000.0) * (volume24h / tvl) * 365.0


def turnover(volume24h: float, tvl: float) -> float:
    return volume24h / tvl if tvl else 0.0


def outlook_probability(prediction: dict | None) -> float:
    """DeFiLlama predictions.predictedProbability for Stable/Up classes."""
    if not prediction:
        return 0.5
    klass = str(prediction.get("predictedClass") or "").lower()
    try:
        prob = float(prediction.get("predictedProbability"))
    except (TypeError, ValueError):
        return 0.5
    if klass in ("up", "stable", "stable/up", "stable/up"):
        return max(0.0, min(1.0, prob))
    if klass in ("down", "falling", "decreasing"):
        return max(0.0, min(1.0, 1.0 - prob))
    return 0.5


def is_bearish_outlook(prediction: dict | None) -> bool:
    if not prediction:
        return False
    klass = str(prediction.get("predictedClass") or "").lower()
    try:
        prob = float(prediction.get("predictedProbability"))
    except (TypeError, ValueError):
        return False
    return klass in ("down", "falling", "decreasing") and prob >= 0.5


def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


def score_pool(*, fee_apr_value: float, tvl: float, turnover_value: float,
               apy: float, apy_mean30d: float, outlook_prob: float,
               atr_pct_4h: float, verified: bool) -> tuple[float, dict]:
    """0-100 composite. Weights sum to 100.

    fee APR        15  fee_apr / 25% clipped
    TVL depth      15  log10(tvl / 1M) / log10(200) clipped  (1M -> 0, 200M -> 1)
    turnover       15  (vol/tvl) / 3 clipped
    APY stability  15  1 - |apy-mean30d| / max(mean30d, 1)
    outlook        15  predicted probability of Stable/Up
    ATR penalty    15  1 - atr_4h / 6% clipped (tight candles are LP-friendly)
    verified       10  on-chain verification status
    """
    parts = {
        "fee_apr": 15 * clamp(fee_apr_value / 0.25),
        "tvl": 15 * clamp(math.log10(max(tvl, 1) / 1_000_000) / math.log10(200)),
        "turnover": 15 * clamp(turnover_value / 3.0),
        "apy_stability": 15 * clamp(
            1 - abs(apy - apy_mean30d) / max(apy_mean30d, 1.0)),
        "outlook": 15 * clamp(outlook_prob),
        "atr": 15 * clamp(1 - atr_pct_4h / 0.06),
        "verified": 10.0 if verified else 0.0,
    }
    total = round(sum(parts.values()), 1)
    return total, {k: round(v, 1) for k, v in parts.items()}


# ---------------------------------------------------------------- actions
def decide_action(*, opened: bool, price: float, lower: float, upper: float,
                  atr_now: float, atr_at_open: float | None,
                  bearish: bool) -> tuple[str, list[str]]:
    """Return (action, reasons).

    action in {NEW POSITION, IN RANGE, RE-RANGE}
    """
    reasons: list[str] = []
    dist = distance_to_edges(price, lower, upper)

    if opened:
        return "NEW POSITION", ["no open range on record"]

    if not dist["in_range"]:
        side = "below lower" if price < lower else "above upper"
        reasons.append(f"price {side} edge ({price:,.4g} vs {lower:,.4g}-{upper:,.4g})")

    edge_band = C.RANGE_EDGE_FRACTION * dist["width_pct"]
    if dist["in_range"] and min(dist["down_pct"], dist["up_pct"]) <= edge_band:
        side = "lower" if dist["down_pct"] < dist["up_pct"] else "upper"
        reasons.append(
            f"price within {C.RANGE_EDGE_FRACTION:.0%} of width of {side} edge "
            f"({min(dist['down_pct'], dist['up_pct']):.2%})"
        )

    if atr_at_open and atr_at_open > 0 and atr_now > atr_at_open * C.ATR_REGIME_SHIFT:
        reasons.append(
            f"volatility regime shift: ATR {atr_now:.2%} vs {atr_at_open:.2%} at open "
            f"({atr_now / atr_at_open:.1f}x)"
        )

    if bearish:
        reasons.append("outlook flipped bearish")

    if reasons:
        return "RE-RANGE", reasons
    return "IN RANGE", []
