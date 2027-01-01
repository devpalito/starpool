# StarPool monitor run

- Run at: 2027-01-01T16:43:56+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 14
- IN RANGE (silent): 6
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 2
  - deferred: NVDAc / WETH, NVDAc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,613 | 1,535 - 1,656 | 1,552 - 1,674 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.914e+04 | 4.726e+04 - 5.159e+04 | 4.71e+04 - 5.119e+04 | - |
| LINK / WETH | Ethereum | IN RANGE | 7.568 | 7.109 - 7.795 | 7.188 - 7.948 | - |
| cbBTC / WETH | Base | IN RANGE | 4.884e+04 | 4.742e+04 - 5.126e+04 | 4.686e+04 - 5.083e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.914e+04 | 4.687e+04 - 5.189e+04 | 4.671e+04 - 5.158e+04 | 2473 |
| USDC / USDT | Ethereum | IN RANGE | 0.995 | 0.9735 - 1.021 | 0.9691 - 1.021 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.893e+04 | 4.724e+04 - 5.116e+04 | 4.711e+04 - 5.076e+04 | - |
| EURCV / USDC | Ethereum | RE-RANGE | 1.051 | 1.015 - 1.095 | 1.013 - 1.088 | 2474 |
| AAVE / WETH | Ethereum | RE-RANGE | 97.86 | 88.2 - 99.44 | 92.18 - 103.5 | 2475 |
| WETH / USDC | Ethereum | RE-RANGE | 1,615 | 1,535 - 1,669 | 1,553 - 1,678 | 2476 |
| WETH / USDC | Ethereum | RE-RANGE | 1,613 | 1,539 - 1,664 | 1,552 - 1,674 | 2477 |
| WETH / USDT | Ethereum | RE-RANGE | 1,618 | 1,539 - 1,666 | 1,559 - 1,678 | 2478 |
| WETH / DAI | Ethereum | RE-RANGE | 1,618 | 1,546 - 1,659 | 1,565 - 1,671 | 2479 |
| UNI / WETH | Ethereum | RE-RANGE | 4.893 | 4.579 - 5.096 | 4.622 - 5.164 | 2480 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.918e+04 | 4.729e+04 - 5.1e+04 | 4.743e+04 - 5.093e+04 | 2481 |
| FLUID / WETH | Ethereum | RE-RANGE | 1.535 | 1.131 - 1.454 | 1.343 - 1.727 | 2482 |
| cbZEC / USDC | Base | RE-RANGE | 1,040 | 938.5 - 1,109 | 967.2 - 1,113 | 2483 |
| cbZEC / WETH | Base | RE-RANGE | 1,040 | 930.8 - 1,117 | 958.2 - 1,121 | 2484 |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 135.5 | 130.3 - 140.5 | 130.6 - 140.3 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 135.9 | 129.7 - 141 | 130.6 - 141.2 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **EURCV / USDC** - outlook flipped bearish
- **AAVE / WETH** - price within 20% of width of upper edge (1.62%)
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
