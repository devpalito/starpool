# StarPool monitor run

- Run at: 2026-12-24T20:51:45+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: WBTC / USDC, WBTC / WETH, ants / USDC, NVDAc / WETH, cbZEC / WETH, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,540 | 1,475 - 1,610 | 1,473 - 1,606 | 1986 |
| USDC / USDT | Ethereum | IN RANGE | 0.9993 | 0.9731 - 1.021 | 0.9749 - 1.024 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.834e+04 | 4.708e+04 - 5.262e+04 | 4.552e+04 - 5.117e+04 | 1987 |
| cbBTC / USDC | Base | RE-RANGE | 4.834e+04 | 4.59e+04 - 5.138e+04 | 4.56e+04 - 5.108e+04 | 1988 |
| WETH / USDC | Ethereum | RE-RANGE | 1,542 | 1,475 - 1,614 | 1,473 - 1,611 | 1989 |
| WETH / USDC | Ethereum | RE-RANGE | 1,542 | 1,469 - 1,616 | 1,468 - 1,616 | 1990 |
| LINK / WETH | Ethereum | RE-RANGE | 7.765 | 7.505 - 8.217 | 7.409 - 8.121 | 1991 |
| WETH / USDT | Ethereum | RE-RANGE | 1,541 | 1,475 - 1,613 | 1,473 - 1,610 | 1992 |
| WETH / USDC | Ethereum | RE-RANGE | 1,542 | 1,474 - 1,615 | 1,472 - 1,613 | 1993 |
| WETH / DAI | Ethereum | RE-RANGE | 1,540 | 1,477 - 1,611 | 1,473 - 1,607 | 1994 |
| cbBTC / WETH | Base | RE-RANGE | 4.83e+04 | 4.637e+04 - 5.13e+04 | 4.586e+04 - 5.074e+04 | 1995 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.83e+04 | 4.608e+04 - 5.111e+04 | 4.581e+04 - 5.079e+04 | 1996 |
| AAVE / WETH | Ethereum | RE-RANGE | 92.66 | 88.42 - 98.76 | 87.55 - 97.77 | 1997 |
| WBTC / USDC | Ethereum | RE-RANGE (deferred) | 4.832e+04 | 4.468e+04 - 4.916e+04 | 4.594e+04 - 5.07e+04 | - |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.833e+04 | 4.66e+04 - 5.111e+04 | 4.607e+04 - 5.059e+04 | - |
| ants / USDC | Base | RE-RANGE (deferred) | 0.4685 | 0.4054 - 0.5212 | 0.4099 - 0.5271 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 140.8 | 135.4 - 147.8 | 134.7 - 146.9 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 746.6 | 664.8 - 854.8 | 653.3 - 839.9 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 744.3 | 663 - 852.4 | 651.2 - 837.3 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDC** - price within 20% of width of upper edge (1.74%); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
