# StarPool monitor run

- Run at: 2026-12-17T13:02:32+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 16
- IN RANGE (silent): 3
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 2
  - deferred: NVDAc / USDC, ANTc / USDC
- Pools that failed: 2
  - AAVE / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))
  - WETH / USDC: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.563e+04 | 4.253e+04 - 4.838e+04 | 4.282e+04 - 4.843e+04 | 964 |
| WETH / USDC | Ethereum | IN RANGE | 1,441 | 1,343 - 1,497 | 1,364 - 1,517 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.997 | 0.9731 - 1.021 | 0.9699 - 1.024 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,439 | 1,352 - 1,489 | 1,368 - 1,510 | 965 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.565e+04 | 4.326e+04 - 4.772e+04 | 4.368e+04 - 4.762e+04 | 966 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.567e+04 | 4.31e+04 - 4.777e+04 | 4.349e+04 - 4.786e+04 | 967 |
| WBTC / WETH | Ethereum | IN RANGE | 4.564e+04 | 4.301e+04 - 4.722e+04 | 4.358e+04 - 4.771e+04 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.565e+04 | 4.324e+04 - 4.838e+04 | 4.337e+04 - 4.793e+04 | 968 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.64 | 87.49 - 96.23 | 87.1 - 96.18 | - |
| UNI / WETH | Ethereum | RE-RANGE | 3.989 | 3.771 - 4.185 | 3.789 - 4.189 | 969 |
| WETH / DAI | Ethereum | RE-RANGE | 1,440 | 1,361 - 1,488 | 1,372 - 1,509 | 970 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.566e+04 | 4.273e+04 - 4.81e+04 | 4.315e+04 - 4.817e+04 | 971 |
| WETH / USDT | Ethereum | RE-RANGE | 1,440 | 1,350 - 1,498 | 1,365 - 1,514 | 972 |
| LINK / WETH | Ethereum | RE-RANGE | 7.475 | 6.989 - 7.905 | 7.023 - 7.926 | 973 |
| WETH / USDC | Ethereum | RE-RANGE | 1,440 | 1,342 - 1,499 | 1,362 - 1,517 | - |
| MNT / USDe | Ethereum | RE-RANGE | 0.2013 | 0.1765 - 0.2269 | 0.1762 - 0.2265 | 974 |
| NVDAc / WETH | Base | RE-RANGE | 129.2 | 123.4 - 136.3 | 122.7 - 135.6 | 975 |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 129.1 | 121.7 - 137 | 121.2 - 136.9 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 133.4 | 120.9 - 146.4 | 120.6 - 146.1 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
