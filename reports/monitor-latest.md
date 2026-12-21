# StarPool monitor run

- Run at: 2026-12-21T03:04:43+00:00
- Positions checked: 20
- NEW POSITION: 1
- RE-RANGE: 12
- IN RANGE (silent): 7
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 1
  - deferred: ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,502 | 1,453 - 1,588 | 1,433 - 1,571 | - |
| LINK / WETH | Ethereum | IN RANGE | 7.739 | 7.571 - 8.153 | 7.425 - 8.053 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.56e+04 | 4.463e+04 - 4.883e+04 | 4.353e+04 - 4.768e+04 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,503 | 1,463 - 1,569 | 1,448 - 1,559 | 1455 |
| WETH / USDC | Ethereum | RE-RANGE | 1,504 | 1,450 - 1,583 | 1,436 - 1,572 | 1456 |
| AAVE / WETH | Ethereum | IN RANGE | 92.75 | 90.91 - 99.23 | 88.35 - 97.16 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.565e+04 | 4.48e+04 - 4.906e+04 | 4.362e+04 - 4.768e+04 | 1457 |
| WBTC / WETH | Ethereum | IN RANGE | 4.565e+04 | 4.44e+04 - 4.751e+04 | 4.405e+04 - 4.725e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9959 | 0.9731 - 1.021 | 0.9603 - 1.032 | - |
| UNI / WETH | Ethereum | RE-RANGE | 4.351 | 4.168 - 4.598 | 4.131 - 4.571 | 1458 |
| WETH / USDT | Ethereum | RE-RANGE | 1,504 | 1,451 - 1,580 | 1,438 - 1,570 | 1459 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.565e+04 | 4.414e+04 - 4.767e+04 | 4.384e+04 - 4.746e+04 | 1460 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.583e+04 | 4.427e+04 - 4.753e+04 | 4.419e+04 - 4.747e+04 | 1461 |
| WETH / USDC | Ethereum | RE-RANGE | 1,497 | 1,447 - 1,586 | 1,425 - 1,568 | 1462 |
| cbBTC / WETH | Base | RE-RANGE | 4.581e+04 | 4.466e+04 - 4.875e+04 | 4.369e+04 - 4.792e+04 | 1463 |
| EURCV / USDC | Ethereum | NEW POSITION | 1.067 | - | 1.048 - 1.085 | 1464 |
| NVDAc / WETH | Base | RE-RANGE | 141.2 | 134 - 143.8 | 136.2 - 146.2 | 1465 |
| cbZEC / USDC | Base | RE-RANGE | 668.8 | 586.2 - 717.9 | 602.9 - 734.6 | 1466 |
| ANTc / USDC | Base | RE-RANGE (deferred) | 148.9 | 138.5 - 166.2 | 134.6 - 163.2 | - |
| NVDAc / USDC | Base | IN RANGE | 140.6 | 133.5 - 145.9 | 134.7 - 146.5 | - |

## Why each action fired

- **WETH / DAI** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - price within 20% of width of lower edge (1.86%)
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **cbZEC / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
