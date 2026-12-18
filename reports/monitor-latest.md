# StarPool monitor run

- Run at: 2026-12-18T02:58:06+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: LINK / WETH, WBTC / WETH, MNT / USDe, ANTc / USDC, cbZEC / WETH, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.434e+04 | 4.212e+04 - 4.823e+04 | 4.121e+04 - 4.747e+04 | 1050 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.451e+04 | 4.274e+04 - 4.777e+04 | 4.191e+04 - 4.712e+04 | 1051 |
| USDC / USDT | Ethereum | IN RANGE | 1.004 | 0.9731 - 1.021 | 0.9752 - 1.034 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,416 | 1,362 - 1,533 | 1,328 - 1,504 | 1052 |
| cbBTC / WETH | Base | RE-RANGE | 4.442e+04 | 4.304e+04 - 4.756e+04 | 4.213e+04 - 4.672e+04 | 1053 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.44 | 87.16 - 97.16 | 86.48 - 96.4 | 1054 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.44e+04 | 4.284e+04 - 4.748e+04 | 4.202e+04 - 4.678e+04 | 1055 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.44e+04 | 4.294e+04 - 4.739e+04 | 4.212e+04 - 4.668e+04 | 1056 |
| WETH / USDC | Ethereum | RE-RANGE | 1,418 | 1,364 - 1,533 | 1,331 - 1,505 | 1057 |
| WETH / USDC | Ethereum | RE-RANGE | 1,419 | 1,364 - 1,535 | 1,330 - 1,508 | 1058 |
| WETH / USDT | Ethereum | RE-RANGE | 1,419 | 1,364 - 1,533 | 1,333 - 1,505 | 1059 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.44e+04 | 4.262e+04 - 4.771e+04 | 4.183e+04 - 4.696e+04 | 1060 |
| WETH / DAI | Ethereum | RE-RANGE | 1,418 | 1,396 - 1,550 | 1,335 - 1,502 | 1061 |
| LINK / WETH | Ethereum | RE-RANGE (deferred) | 7.477 | 7.122 - 8.01 | 7.017 - 7.936 | - |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.451e+04 | 4.341e+04 - 4.744e+04 | 4.246e+04 - 4.657e+04 | - |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.1914 | 0.1702 - 0.2188 | 0.1674 - 0.2153 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 136.3 | 126.3 - 153.6 | 122.6 - 150 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 669.7 | 628.1 - 711.4 | 627.3 - 712.2 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 642.4 | 609.5 - 723.4 | 583.7 - 701.1 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / DAI** - price within 20% of width of lower edge (1.56%); outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
