# StarPool monitor run

- Run at: 2026-12-17T16:55:05+00:00
- Positions checked: 20
- NEW POSITION: 1
- RE-RANGE: 17
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: WETH / USDT, MNT / USDe, NVDAc / WETH, NVDAc / USDC, ANTc / USDC, cbZEC / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.561e+04 | 4.245e+04 - 4.833e+04 | 4.28e+04 - 4.843e+04 | 990 |
| WETH / USDC | Ethereum | RE-RANGE | 1,469 | 1,343 - 1,497 | 1,390 - 1,549 | 991 |
| USDC / USDT | Ethereum | IN RANGE | 0.9981 | 0.9731 - 1.021 | 0.9687 - 1.027 | - |
| WBTC / USDT | Ethereum | NEW POSITION | 4.565e+04 | - | 4.339e+04 - 4.791e+04 | 992 |
| WBTC / WETH | Ethereum | IN RANGE | 4.564e+04 | 4.301e+04 - 4.722e+04 | 4.38e+04 - 4.748e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,465 | 1,371 - 1,515 | 1,388 - 1,543 | 993 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.57e+04 | 4.316e+04 - 4.727e+04 | 4.366e+04 - 4.774e+04 | 994 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.568e+04 | 4.304e+04 - 4.759e+04 | 4.355e+04 - 4.78e+04 | 995 |
| cbBTC / WETH | Base | RE-RANGE | 4.561e+04 | 4.277e+04 - 4.738e+04 | 4.341e+04 - 4.781e+04 | 996 |
| AAVE / WETH | Ethereum | RE-RANGE | 93.14 | 87.66 - 96.83 | 88.51 - 97.77 | 997 |
| WETH / DAI | Ethereum | RE-RANGE | 1,471 | 1,402 - 1,549 | 1,399 - 1,543 | 998 |
| WETH / USDC | Ethereum | RE-RANGE | 1,469 | 1,370 - 1,527 | 1,389 - 1,549 | 999 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.566e+04 | 4.294e+04 - 4.81e+04 | 4.324e+04 - 4.807e+04 | 1000 |
| LINK / WETH | Ethereum | RE-RANGE | 7.546 | 7.054 - 7.95 | 7.107 - 7.986 | 1001 |
| WETH / USDT | Ethereum | RE-RANGE (deferred) | 1,470 | 1,372 - 1,522 | 1,392 - 1,549 | - |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.1999 | 0.1744 - 0.2242 | 0.1749 - 0.2248 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 136.4 | 126 - 141.1 | 128.6 - 144.2 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 135.9 | 126.2 - 143.3 | 127.3 - 144.4 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 136.6 | 121.3 - 147.3 | 123.3 - 150 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 660.1 | 586.3 - 691.5 | 616.8 - 703.5 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of upper edge (1.89%)
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
