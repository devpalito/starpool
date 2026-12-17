# StarPool monitor run

- Run at: 2026-12-17T14:59:15+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 16
- IN RANGE (silent): 3
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 4
  - deferred: MNT / USDe, NVDAc / WETH, NVDAc / USDC, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,448 | 1,343 - 1,497 | 1,371 - 1,525 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.539e+04 | 4.282e+04 - 4.843e+04 | 4.245e+04 - 4.833e+04 | 978 |
| USDC / USDT | Ethereum | IN RANGE | 1.004 | 0.9731 - 1.021 | 0.9766 - 1.032 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,443 | 1,368 - 1,510 | 1,371 - 1,515 | 979 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.522e+04 | 4.368e+04 - 4.762e+04 | 4.316e+04 - 4.727e+04 | 980 |
| WBTC / WETH | Ethereum | IN RANGE | 4.53e+04 | 4.301e+04 - 4.722e+04 | 4.322e+04 - 4.738e+04 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.532e+04 | 4.349e+04 - 4.786e+04 | 4.304e+04 - 4.759e+04 | 981 |
| cbBTC / WETH | Base | RE-RANGE | 4.508e+04 | 4.337e+04 - 4.793e+04 | 4.277e+04 - 4.738e+04 | 982 |
| AAVE / WETH | Ethereum | RE-RANGE | 92.24 | 87.1 - 96.18 | 87.66 - 96.83 | 983 |
| UNI / WETH | Ethereum | RE-RANGE | 4.048 | 3.789 - 4.189 | 3.839 - 4.258 | 984 |
| WETH / DAI | Ethereum | RE-RANGE | 1,475 | 1,372 - 1,509 | 1,402 - 1,549 | 985 |
| WETH / USDC | Ethereum | RE-RANGE | 1,448 | 1,362 - 1,517 | 1,370 - 1,527 | 986 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.552e+04 | 4.315e+04 - 4.817e+04 | 4.294e+04 - 4.81e+04 | 987 |
| WETH / USDT | Ethereum | RE-RANGE | 1,447 | 1,365 - 1,514 | 1,372 - 1,522 | 988 |
| LINK / WETH | Ethereum | RE-RANGE | 7.502 | 7.023 - 7.926 | 7.054 - 7.95 | 989 |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.1993 | 0.1762 - 0.2265 | 0.1744 - 0.2242 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 133.5 | 122.7 - 135.6 | 126 - 141.1 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 134.7 | 121.2 - 136.9 | 126.2 - 143.3 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 134.3 | 120.6 - 146.1 | 121.3 - 147.3 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **MNT / USDe** - outlook flipped bearish
- **NVDAc / WETH** - price within 20% of width of upper edge (1.59%); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
