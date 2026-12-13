"""Chart rendering: per-position candlesticks and the daily summary panel."""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

from . import config as C  # noqa: E402

GREEN = "#0f9d58"
RED = "#d93025"
INK = "#1a1a1a"
MUTED = "#6b7280"
BAND = "#c8e6c9"
EDGE = "#2e7d32"


def _figsize():
    return (14, 8)


def chart_path(pos: dict) -> Path:
    stem = f"{pos['chain'].lower()}-{pos['base_symbol'].lower().replace(' ', '')}-{pos['fee_tier']}"
    return C.CHART_DIR / f"{stem}.png"


def plot_candles(candles: list[list[float]], pos: dict, out_path: Path,
                 title_suffix: str = "") -> Path:
    """Manual OHLC bars + shaded range zone. 1400x800 px at dpi=100."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    data = candles[-C.CHART_CANDLES:]
    if not data:
        raise ValueError("no candles to plot")

    fig, ax = plt.subplots(figsize=_figsize(), dpi=100)
    times = [datetime.fromtimestamp(c[0], tz=timezone.utc) for c in data]
    width_days = 0.62 / 6.0  # 4h bars, ~62% of slot

    for t, o, h, l, c, *_ in data:
        dt = datetime.fromtimestamp(t, tz=timezone.utc)
        colour = GREEN if c >= o else RED
        ax.vlines(dt, l, h, color=colour, linewidth=1.1, zorder=3)
        body_low, body_high = min(o, c), max(o, c)
        if body_high - body_low < (h - l) * 0.02:  # doji-ish: keep a visible body
            body_high = body_low + max((h - l) * 0.02, 1e-9)
        ax.add_patch(Rectangle((mdates.date2num(dt) - width_days / 2, body_low),
                               width_days, body_high - body_low,
                               facecolor=colour, edgecolor=colour, zorder=4))

    lower, upper = pos["lower"], pos["upper"]
    ax.axhspan(lower, upper, color=BAND, alpha=0.35, zorder=1,
               label=f"LP range {lower:,.2f} - {upper:,.2f}")
    ax.axhline(lower, color=EDGE, linestyle="--", linewidth=1.2, zorder=5)
    ax.axhline(upper, color=EDGE, linestyle="--", linewidth=1.2, zorder=5)
    price = pos["price"]
    ax.axhline(price, color=INK, linewidth=1.6, zorder=6,
               label=f"price {price:,.2f}")

    lo = min(lower, min(c[3] for c in data))
    hi = max(upper, max(c[2] for c in data))
    pad = (hi - lo) * 0.06 or hi * 0.02
    ax.set_ylim(lo - pad, hi + pad)
    ax.set_xlim(mdates.date2num(times[0]) - 0.4, mdates.date2num(times[-1]) + 0.4)

    ax.set_title(f"{pos['display']} {pos['fee_label']} | {pos['chain']} "
                 f"{pos['project']}{title_suffix}", fontsize=15, color=INK,
                 loc="left", pad=12)
    ax.set_ylabel(f"Price ({pos['base_symbol']} in USD)", color=MUTED)
    ax.set_xlabel("4h candles (UTC)", color=MUTED)
    ax.grid(True, color="#e5e7eb", linewidth=0.7, zorder=0)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b\n%H:%M"))
    ax.xaxis.set_major_locator(mdates.AutoDateLocator(maxticks=8))
    ax.tick_params(colors=MUTED)

    subtitle = (f"ATR(14) 4h {pos['atr_pct_4h']:.2f}%  |  width {pos['width_pct']:.2f}%  |  "
                f"score {pos['score']}/100  |  in range {pos['position_in_range']:.0f}%  |  "
                f"{pos['verification']['status']}")
    fig.text(0.125, 0.955, subtitle, fontsize=10, color=MUTED)
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    fig.text(0.125, 0.015,
             "StarPool - recommendation only; move liquidity manually. "
             f"Pool {pos['address']} on {pos['chain']}",
             fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0, 0.03, 1, 0.94))
    fig.savefig(out_path, dpi=100, facecolor="white")
    plt.close(fig)
    return out_path


def plot_summary(rows: list[dict], out_path: Path, when: str = "") -> Path:
    """Daily report panel: score, DefiLlama APY and fee APR per position."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rows = rows[:12]
    if not rows:
        raise ValueError("no rows for summary chart")
    chain_short = {"Ethereum": "ETH", "Base": "BASE"}
    labels = [f"{r['display']}\n{r['fee_label']} - {chain_short.get(r['chain'], r['chain'])}"
              for r in rows]
    scores = [r["score"] for r in rows]
    apy = [r["apy"] for r in rows]
    fee = [r["fee_apr"] for r in rows]

    fig, axes = plt.subplots(1, 3, figsize=_figsize(), dpi=100,
                             sharey=True)
    y = list(range(len(rows)))[::-1]
    for ax, values, title, colour in (
        (axes[0], scores, "Pool score (0-100)", "#1565c0"),
        (axes[1], apy, "DeFiLlama APY (%)", GREEN),
        (axes[2], fee, "Est. fee APR (%)", "#f9a825"),
    ):
        ax.barh(y, values, color=colour, height=0.6)
        ax.set_title(title, fontsize=12, loc="left", color=INK)
        ax.grid(True, axis="x", color="#e5e7eb", linewidth=0.7)
        ax.set_axisbelow(True)
        ax.set_xlim(0, max(max(values) * 1.18, 0.01))
        for yi, v in zip(y, values):
            ax.text(v, yi, f" {v:,.2f}", va="center", fontsize=8, color=MUTED)
        ax.tick_params(colors=MUTED, labelsize=8)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(labels, fontsize=8)
    fig.suptitle(f"StarPool daily report - {when}", fontsize=15, x=0.02,
                 ha="left", color=INK)
    fig.text(0.02, 0.015,
             "Est. fee APR = fee_tier x (24h volume / TVL) x 365 - an optimistic "
             "upper bound, not realised yield.", fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0, 0.04, 1, 0.95))
    fig.savefig(out_path, dpi=100, facecolor="white")
    plt.close(fig)
    return out_path
