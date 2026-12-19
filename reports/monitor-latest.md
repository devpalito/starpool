# StarPool monitor run

- Run at: 2026-12-19T02:54:45+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 19
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 7
  - deferred: WBTC / WETH, UNI / WETH, MNT / USDe, NVDAc / WETH, NVDAc / USDC, ANTc / USDC, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.686e+04 | 4.314e+04 - 4.918e+04 | 4.375e+04 - 4.998e+04 | 1196 |
| WETH / USDC | Ethereum | RE-RANGE | 1,565 | 1,460 - 1,623 | 1,480 - 1,650 | 1197 |
| WETH / DAI | Ethereum | RE-RANGE | 1,563 | 1,413 - 1,580 | 1,481 - 1,645 | 1198 |
| WETH / USDT | Ethereum | RE-RANGE | 1,565 | 1,461 - 1,617 | 1,483 - 1,646 | 1199 |
| AAVE / WETH | Ethereum | RE-RANGE | 98.51 | 93.04 - 104.2 | 93.35 - 103.7 | 1200 |
| USDC / USDT | Ethereum | IN RANGE | 1.003 | 0.9731 - 1.021 | 0.9713 - 1.034 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,563 | 1,459 - 1,626 | 1,477 - 1,649 | 1201 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.698e+04 | 4.406e+04 - 4.852e+04 | 4.464e+04 - 4.932e+04 | 1202 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.68e+04 | 4.433e+04 - 4.83e+04 | 4.461e+04 - 4.899e+04 | 1203 |
| cbBTC / WETH | Base | RE-RANGE | 4.686e+04 | 4.401e+04 - 4.863e+04 | 4.443e+04 - 4.928e+04 | 1204 |
| LINK / WETH | Ethereum | RE-RANGE | 8.013 | 7.56 - 8.378 | 7.58 - 8.446 | 1205 |
| WETH / USDC | Ethereum | RE-RANGE | 1,565 | 1,458 - 1,626 | 1,479 - 1,652 | 1206 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.68e+04 | 4.421e+04 - 4.843e+04 | 4.451e+04 - 4.909e+04 | 1207 |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.692e+04 | 4.441e+04 - 4.813e+04 | 4.495e+04 - 4.889e+04 | - |
| UNI / WETH | Ethereum | RE-RANGE (deferred) | 4.422 | 4.147 - 4.611 | 4.158 - 4.686 | - |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.2015 | 0.1805 - 0.2321 | 0.1763 - 0.2267 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 141.5 | 132.6 - 149.5 | 133.1 - 150 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 141.2 | 132.4 - 150.7 | 131.7 - 150.7 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 153.6 | 136.3 - 167.2 | 137.7 - 169.4 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 679.5 | 628.3 - 743.3 | 620.5 - 738.5 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - price within 20% of width of upper edge (1.11%)
- **WETH / USDT** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
