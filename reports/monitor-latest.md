# StarPool monitor run

- Run at: 2026-12-29T12:29:46+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 14
- IN RANGE (silent): 6
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 2
  - deferred: ANTc / USDC, NVDAc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,547 | 1,524 - 1,618 | 1,497 - 1,598 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,548 | 1,525 - 1,617 | 1,497 - 1,598 | 2347 |
| cbBTC / USDC | Base | RE-RANGE | 4.831e+04 | 4.677e+04 - 5.084e+04 | 4.637e+04 - 5.026e+04 | 2348 |
| WETH / DAI | Ethereum | RE-RANGE | 1,546 | 1,536 - 1,617 | 1,499 - 1,593 | 2349 |
| WBTC / WETH | Ethereum | IN RANGE | 4.834e+04 | 4.674e+04 - 5.017e+04 | 4.65e+04 - 5.018e+04 | - |
| cbBTC / WETH | Base | IN RANGE | 4.875e+04 | 4.733e+04 - 5.158e+04 | 4.727e+04 - 5.024e+04 | - |
| AAVE / WETH | Ethereum | RE-RANGE | 94.68 | 92.68 - 101.2 | 90.28 - 99.08 | 2350 |
| USDC / USDT | Ethereum | IN RANGE | 0.9966 | 0.9735 - 1.021 | 0.9731 - 1.02 | - |
| LINK / WETH | Ethereum | RE-RANGE | 7.514 | 7.44 - 8.092 | 7.219 - 7.81 | 2351 |
| WBTC / WETH | Ethereum | IN RANGE | 4.834e+04 | 4.697e+04 - 5.083e+04 | 4.688e+04 - 4.98e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,548 | 1,527 - 1,626 | 1,496 - 1,601 | 2352 |
| cbBTC / WETH | Base | RE-RANGE | 4.833e+04 | 4.647e+04 - 5.13e+04 | 4.606e+04 - 5.061e+04 | 2353 |
| WETH / USDC | Ethereum | RE-RANGE | 1,548 | 1,522 - 1,619 | 1,498 - 1,598 | 2354 |
| WETH / USDT | Ethereum | RE-RANGE | 1,547 | 1,526 - 1,618 | 1,497 - 1,596 | 2355 |
| UNI / WETH | Ethereum | RE-RANGE | 4.672 | 4.45 - 4.923 | 4.347 - 4.997 | 2356 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.827e+04 | 4.751e+04 - 5.054e+04 | 4.667e+04 - 4.986e+04 | 2357 |
| NVDAc / WETH | Base | RE-RANGE | 141.2 | 137.9 - 147.6 | 136.2 - 146.3 | 2358 |
| ANTc / USDC | Base | RE-RANGE (deferred) | 153.3 | 143.9 - 164.7 | 143.3 - 163.4 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 140.7 | 136.3 - 148 | 134.6 - 146.8 | - |
| cbZEC / USDC | Base | IN RANGE | 811.6 | 735.6 - 882.1 | 768.7 - 854.5 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / DAI** - price within 20% of width of lower edge (0.66%)
- **AAVE / WETH** - outlook flipped bearish
- **LINK / WETH** - price within 20% of width of lower edge (0.98%); outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
