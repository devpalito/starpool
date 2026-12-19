# StarPool monitor run

- Run at: 2026-12-19T01:07:23+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: UNI / WETH, MNT / USDe, NVDAc / WETH, NVDAc / USDC, ANTc / USDC, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.616e+04 | 4.262e+04 - 4.871e+04 | 4.314e+04 - 4.918e+04 | 1184 |
| WETH / USDC | Ethereum | RE-RANGE | 1,542 | 1,383 - 1,564 | 1,458 - 1,626 | 1185 |
| WETH / USDC | Ethereum | RE-RANGE | 1,541 | 1,430 - 1,598 | 1,460 - 1,623 | 1186 |
| WETH / DAI | Ethereum | IN RANGE | 1,542 | 1,413 - 1,580 | 1,463 - 1,621 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,539 | 1,431 - 1,592 | 1,461 - 1,617 | 1187 |
| USDC / USDT | Ethereum | IN RANGE | 0.9958 | 0.9731 - 1.021 | 0.9651 - 1.027 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.632e+04 | 4.378e+04 - 4.795e+04 | 4.433e+04 - 4.83e+04 | 1188 |
| cbBTC / WETH | Base | RE-RANGE | 4.632e+04 | 4.311e+04 - 4.782e+04 | 4.401e+04 - 4.863e+04 | 1189 |
| LINK / WETH | Ethereum | RE-RANGE | 7.969 | 7.425 - 8.234 | 7.56 - 8.378 | 1190 |
| WETH / USDC | Ethereum | RE-RANGE | 1,543 | 1,429 - 1,600 | 1,459 - 1,626 | 1191 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.632e+04 | 4.367e+04 - 4.807e+04 | 4.421e+04 - 4.843e+04 | 1192 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.629e+04 | 4.345e+04 - 4.802e+04 | 4.406e+04 - 4.852e+04 | 1193 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.627e+04 | 4.4e+04 - 4.772e+04 | 4.441e+04 - 4.813e+04 | 1194 |
| AAVE / WETH | Ethereum | RE-RANGE | 98.6 | 90.88 - 101.6 | 93.04 - 104.2 | 1195 |
| UNI / WETH | Ethereum | RE-RANGE (deferred) | 4.379 | 4.171 - 4.649 | 4.147 - 4.611 | - |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.2063 | 0.1741 - 0.2238 | 0.1805 - 0.2321 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 141 | 126.5 - 143.1 | 132.6 - 149.5 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 141.6 | 131.8 - 150.3 | 132.4 - 150.7 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 151.7 | 136.2 - 171 | 136.3 - 167.2 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 685.8 | 609.1 - 726.6 | 628.3 - 743.3 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of upper edge (1.41%)
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
