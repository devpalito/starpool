# StarPool monitor run

- Run at: 2026-12-27T13:10:17+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 5
- IN RANGE (silent): 14
- Suppressed by 2h dedupe: 0
- Alerts sent: 5
- Alerts deferred by cap (12): 0

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,591 | 1,519 - 1,647 | 1,544 - 1,638 | - |
| WETH / USDT | Ethereum | IN RANGE | 1,591 | 1,506 - 1,632 | 1,542 - 1,640 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,592 | 1,509 - 1,631 | 1,545 - 1,639 | - |
| cbBTC / WETH | Base | IN RANGE | 4.975e+04 | 4.651e+04 - 5.162e+04 | 4.755e+04 - 5.195e+04 | - |
| cbBTC / USDC | Base | IN RANGE | 4.971e+04 | 4.674e+04 - 5.15e+04 | 4.776e+04 - 5.167e+04 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.977e+04 | 4.685e+04 - 5.118e+04 | 4.805e+04 - 5.149e+04 | - |
| WETH / USDT | Ethereum | IN RANGE | 1,592 | 1,531 - 1,621 | 1,546 - 1,638 | - |
| UNI / WETH | Ethereum | RE-RANGE | 4.65 | 4.347 - 4.683 | 4.469 - 4.831 | 2286 |
| LINK / WETH | Ethereum | IN RANGE | 7.886 | 7.44 - 8.092 | 7.64 - 8.132 | - |
| AAVE / WETH | Ethereum | IN RANGE | 95.86 | 88.53 - 98 | 91.89 - 99.83 | - |
| USDC / USDT | Ethereum | IN RANGE | 1.003 | 0.9735 - 1.021 | 0.9762 - 1.029 | - |
| WBTC / USDC | Ethereum | IN RANGE | 4.972e+04 | 4.725e+04 - 5.159e+04 | 4.828e+04 - 5.116e+04 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,591 | 1,538 - 1,614 | 1,550 - 1,632 | 2287 |
| EURCV / USDC | Ethereum | RE-RANGE | 1.074 | 1.062 - 1.086 | 1.062 - 1.086 | 2288 |
| ADI / USDC | Ethereum | RE-RANGE | 6.936 | 6.747 - 7.109 | 6.76 - 7.113 | 2289 |
| WETH / USDC | Ethereum | RE-RANGE | 1,592 | 1,530 - 1,624 | 1,545 - 1,639 | 2290 |
| NVDAc / WETH | Base | IN RANGE | 142.3 | 136.5 - 146 | 138.7 - 145.9 | - |
| cbZEC / USDC | Base | IN RANGE | 803.1 | 735.6 - 882.1 | 758.3 - 847.8 | - |
| NVDAc / USDC | Base | IN RANGE | 141.9 | 133.8 - 147.4 | 135.2 - 148.6 | - |

## Why each action fired

- **UNI / WETH** - price within 20% of width of upper edge (0.70%); outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **EURCV / USDC** - outlook flipped bearish
- **ADI / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
