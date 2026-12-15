# StarPool monitor run

- Run at: 2026-12-15T13:51:24+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: WBTC / WETH, SHFL / USDC, NVDAc / WETH, NVDAc / USDC, ANTc / USDC, cbZEC / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.582e+04 | 4.254e+04 - 4.73e+04 | 4.342e+04 - 4.822e+04 | 667 |
| WETH / USDC | Ethereum | RE-RANGE | 1,395 | 1,318 - 1,429 | 1,339 - 1,451 | 668 |
| WETH / USDC | Ethereum | IN RANGE | 1,397 | 1,311 - 1,436 | 1,333 - 1,462 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.575e+04 | 4.321e+04 - 4.655e+04 | 4.405e+04 - 4.746e+04 | 669 |
| USDC / USDT | Ethereum | IN RANGE | 1.003 | 0.9731 - 1.021 | 0.9748 - 1.032 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.58e+04 | 4.318e+04 - 4.665e+04 | 4.404e+04 - 4.755e+04 | 670 |
| LINK / WETH | Ethereum | RE-RANGE | 6.953 | 6.583 - 7.051 | 6.713 - 7.193 | 671 |
| AAVE / WETH | Ethereum | RE-RANGE | 88.07 | 83.42 - 91.05 | 84.72 - 91.41 | 672 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.575e+04 | 4.315e+04 - 4.66e+04 | 4.384e+04 - 4.766e+04 | 673 |
| WETH / DAI | Ethereum | RE-RANGE | 1,395 | 1,322 - 1,425 | 1,342 - 1,448 | 674 |
| UNI / WETH | Ethereum | RE-RANGE | 3.885 | 3.598 - 3.953 | 3.717 - 4.053 | 675 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.579e+04 | 4.282e+04 - 4.707e+04 | 4.361e+04 - 4.797e+04 | 676 |
| WETH / USDT | Ethereum | RE-RANGE | 1,395 | 1,314 - 1,432 | 1,335 - 1,454 | 677 |
| WETH / USDC | Ethereum | RE-RANGE | 1,397 | 1,311 - 1,437 | 1,333 - 1,462 | 678 |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.579e+04 | 4.352e+04 - 4.72e+04 | 4.397e+04 - 4.761e+04 | - |
| SHFL / USDC | Ethereum | RE-RANGE (deferred) | 0.2706 | 0.2428 - 0.2807 | 0.2494 - 0.2918 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 124.3 | 118.8 - 128.1 | 119.7 - 128.9 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 123.3 | 118.6 - 130.5 | 117.2 - 129.4 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 122.6 | 111.6 - 133.9 | 111.5 - 133.7 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 626.2 | 583.7 - 660.1 | 587.1 - 665.3 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **UNI / WETH** - price within 20% of width of upper edge (1.75%); outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **SHFL / USDC** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **NVDAc / USDC** - outlook flipped bearish
- **ANTc / USDC** - outlook flipped bearish
- **cbZEC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
