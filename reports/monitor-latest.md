# StarPool monitor run

- Run at: 2026-12-21T01:38:06+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 13
- IN RANGE (silent): 7
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 1
  - deferred: ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,517 | 1,453 - 1,588 | 1,450 - 1,585 | - |
| LINK / WETH | Ethereum | IN RANGE | 7.788 | 7.571 - 8.153 | 7.475 - 8.101 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.585e+04 | 4.346e+04 - 4.828e+04 | 4.346e+04 - 4.823e+04 | 1443 |
| WBTC / WETH | Ethereum | IN RANGE | 4.596e+04 | 4.463e+04 - 4.883e+04 | 4.389e+04 - 4.802e+04 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,516 | 1,488 - 1,613 | 1,463 - 1,569 | 1444 |
| cbBTC / WETH | Base | IN RANGE | 4.592e+04 | 4.466e+04 - 4.875e+04 | 4.381e+04 - 4.803e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,517 | 1,460 - 1,594 | 1,450 - 1,583 | 1445 |
| AAVE / WETH | Ethereum | IN RANGE | 93.49 | 90.91 - 99.23 | 89.17 - 97.81 | - |
| WBTC / WETH | Ethereum | RE-RANGE | 4.596e+04 | 4.536e+04 - 4.93e+04 | 4.44e+04 - 4.751e+04 | 1446 |
| UNI / WETH | Ethereum | RE-RANGE | 4.383 | 4.132 - 4.595 | 4.168 - 4.598 | 1447 |
| USDC / USDT | Ethereum | IN RANGE | 0.9978 | 0.9731 - 1.021 | 0.9624 - 1.033 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,516 | 1,462 - 1,592 | 1,451 - 1,580 | 1448 |
| ADI / USDC | Ethereum | RE-RANGE | 6.903 | 6.769 - 7.135 | 6.726 - 7.079 | 1449 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.591e+04 | 4.425e+04 - 4.793e+04 | 4.414e+04 - 4.767e+04 | 1450 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.59e+04 | 4.437e+04 - 4.776e+04 | 4.427e+04 - 4.753e+04 | 1451 |
| WETH / USDC | Ethereum | RE-RANGE | 1,517 | 1,453 - 1,591 | 1,447 - 1,586 | 1452 |
| NVDAc / WETH | Base | RE-RANGE | 138.9 | 135.8 - 145.6 | 134 - 143.8 | 1453 |
| cbZEC / USDC | Base | RE-RANGE | 652.1 | 591.1 - 721.6 | 586.2 - 717.9 | 1454 |
| ANTc / USDC | Base | RE-RANGE (deferred) | 152.3 | 134.6 - 163.6 | 138.5 - 166.2 | - |
| NVDAc / USDC | Base | IN RANGE | 138.7 | 133.5 - 145.9 | 132.7 - 144.6 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of lower edge (1.30%)
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **ADI / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **cbZEC / USDC** - outlook flipped bearish
- **ANTc / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
