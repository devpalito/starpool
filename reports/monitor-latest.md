# StarPool monitor run

- Run at: 2026-12-17T10:54:45+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: WETH / USDC, MNT / USDe, NVDAc / WETH, NVDAc / USDC, ANTc / USDC, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.545e+04 | 4.23e+04 - 4.787e+04 | 4.253e+04 - 4.838e+04 | 952 |
| USDC / USDT | Ethereum | IN RANGE | 1.002 | 0.9731 - 1.021 | 0.974 - 1.03 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,421 | 1,340 - 1,472 | 1,352 - 1,489 | 953 |
| WETH / USDC | Ethereum | RE-RANGE | 1,420 | 1,287 - 1,449 | 1,343 - 1,497 | 954 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.549e+04 | 4.294e+04 - 4.732e+04 | 4.326e+04 - 4.772e+04 | 955 |
| WBTC / WETH | Ethereum | IN RANGE | 4.535e+04 | 4.301e+04 - 4.722e+04 | 4.318e+04 - 4.753e+04 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.544e+04 | 4.276e+04 - 4.725e+04 | 4.31e+04 - 4.777e+04 | 956 |
| WETH / DAI | Ethereum | RE-RANGE | 1,424 | 1,343 - 1,465 | 1,361 - 1,488 | 957 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.86 | 87.52 - 96.15 | 87.49 - 96.23 | 958 |
| cbBTC / WETH | Base | RE-RANGE | 4.581e+04 | 4.255e+04 - 4.731e+04 | 4.324e+04 - 4.838e+04 | 959 |
| UNI / WETH | Ethereum | RE-RANGE | 3.978 | 3.71 - 4.146 | 3.771 - 4.185 | 960 |
| WETH / USDT | Ethereum | RE-RANGE | 1,424 | 1,335 - 1,476 | 1,350 - 1,498 | 961 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.542e+04 | 4.262e+04 - 4.775e+04 | 4.273e+04 - 4.81e+04 | 962 |
| LINK / WETH | Ethereum | RE-RANGE | 7.447 | 6.953 - 7.883 | 6.989 - 7.905 | 963 |
| WETH / USDC | Ethereum | RE-RANGE (deferred) | 1,420 | 1,329 - 1,480 | 1,342 - 1,499 | - |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.2017 | 0.1745 - 0.2243 | 0.1765 - 0.2269 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 129.9 | 122.3 - 134.8 | 123.4 - 136.3 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 129.4 | 121.5 - 136.4 | 121.7 - 137 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 133.7 | 122.5 - 147.2 | 120.9 - 146.4 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 670.6 | 610.8 - 725 | 615.4 - 725.8 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of upper edge (2.06%)
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
