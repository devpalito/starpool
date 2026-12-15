# StarPool monitor run

- Run at: 2026-12-15T08:06:15+00:00
- Positions checked: 20
- NEW POSITION: 1
- RE-RANGE: 16
- IN RANGE (silent): 3
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: WBTC / WETH, NVDAc / WETH, NVDAc / USDC, cbZEC / WETH, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| LINK / WETH | Ethereum | RE-RANGE | 6.817 | 6.737 - 7.216 | 6.583 - 7.051 | 636 |
| WETH / DAI | Ethereum | IN RANGE | 1,368 | 1,323 - 1,423 | 1,315 - 1,421 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.414e+04 | 4.195e+04 - 4.675e+04 | 4.167e+04 - 4.661e+04 | 637 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.413e+04 | 4.284e+04 - 4.59e+04 | 4.262e+04 - 4.564e+04 | 638 |
| WETH / USDC | Ethereum | RE-RANGE | 1,368 | 1,317 - 1,429 | 1,310 - 1,425 | 639 |
| WBTC / WETH | Ethereum | IN RANGE | 4.434e+04 | 4.281e+04 - 4.613e+04 | 4.256e+04 - 4.612e+04 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.433e+04 | 4.284e+04 - 4.6e+04 | 4.265e+04 - 4.601e+04 | 640 |
| AAVE / WETH | Ethereum | RE-RANGE | 85.9 | 81.29 - 88.86 | 82.28 - 89.52 | 641 |
| USDC / USDT | Ethereum | IN RANGE | 0.9965 | 0.9731 - 1.021 | 0.9679 - 1.025 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.413e+04 | 4.279e+04 - 4.59e+04 | 4.258e+04 - 4.568e+04 | 642 |
| SHFL / USDC | Ethereum | NEW POSITION | 0.2712 | - | 0.257 - 0.2854 | 643 |
| UNI / WETH | Ethereum | RE-RANGE | 3.753 | 3.591 - 3.956 | 3.593 - 3.913 | 644 |
| WETH / USDC | Ethereum | RE-RANGE | 1,366 | 1,321 - 1,440 | 1,304 - 1,428 | 645 |
| WETH / USDC | Ethereum | RE-RANGE | 1,365 | 1,312 - 1,431 | 1,303 - 1,428 | 646 |
| WETH / USDT | Ethereum | RE-RANGE | 1,370 | 1,316 - 1,431 | 1,310 - 1,429 | 647 |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.416e+04 | 4.23e+04 - 4.649e+04 | 4.205e+04 - 4.628e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 124.6 | 119.5 - 129.1 | 120 - 129.1 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 124 | 118.4 - 130.1 | 118.4 - 129.7 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 631.8 | 600.1 - 675.7 | 593 - 670.5 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 127.6 | 113.5 - 134.4 | 116.9 - 138.3 | - |

## Why each action fired

- **LINK / WETH** - price within 20% of width of lower edge (1.18%)
- **cbBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
