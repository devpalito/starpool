# StarPool monitor run

- Run at: 2026-12-19T16:49:10+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 19
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: UNI / WETH, MNT / USDe, NVDAc / WETH, ANTc / USDC, cbZEC / USDC, cbZEC / WETH
- Pools that failed: 1
  - cbBTC / USDC: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| USDC / USDT | Ethereum | IN RANGE | 0.9981 | 0.9731 - 1.021 | 0.9722 - 1.024 | - |
| WBTC / WETH | Ethereum | RE-RANGE | 4.715e+04 | 4.516e+04 - 4.942e+04 | 4.519e+04 - 4.912e+04 | 1282 |
| cbBTC / USDC | Base | RE-RANGE | 4.713e+04 | 4.432e+04 - 5.027e+04 | 4.422e+04 - 5.005e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,560 | 1,481 - 1,641 | 1,484 - 1,637 | 1283 |
| WETH / USDC | Ethereum | RE-RANGE | 1,563 | 1,480 - 1,645 | 1,486 - 1,640 | 1284 |
| WETH / USDC | Ethereum | RE-RANGE | 1,563 | 1,481 - 1,643 | 1,487 - 1,639 | 1285 |
| WETH / USDT | Ethereum | RE-RANGE | 1,564 | 1,484 - 1,639 | 1,490 - 1,638 | 1286 |
| LINK / WETH | Ethereum | RE-RANGE | 7.952 | 7.622 - 8.339 | 7.607 - 8.297 | 1287 |
| cbBTC / WETH | Base | RE-RANGE | 4.712e+04 | 4.481e+04 - 4.944e+04 | 4.477e+04 - 4.948e+04 | 1288 |
| AAVE / WETH | Ethereum | RE-RANGE | 96.12 | 90.89 - 100.6 | 91.48 - 100.8 | 1289 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.738e+04 | 4.527e+04 - 4.932e+04 | 4.539e+04 - 4.936e+04 | 1290 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.737e+04 | 4.522e+04 - 4.957e+04 | 4.53e+04 - 4.944e+04 | 1291 |
| WETH / DAI | Ethereum | RE-RANGE | 1,565 | 1,488 - 1,640 | 1,488 - 1,643 | 1292 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.733e+04 | 4.538e+04 - 4.928e+04 | 4.536e+04 - 4.93e+04 | 1293 |
| UNI / WETH | Ethereum | RE-RANGE (deferred) | 4.486 | 4.165 - 4.762 | 4.193 - 4.779 | - |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.2048 | 0.1882 - 0.2236 | 0.1882 - 0.2214 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 140.7 | 133.1 - 148.8 | 133.8 - 147.7 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 151.5 | 135.3 - 166.8 | 135.6 - 167.3 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 659.9 | 607.4 - 712.4 | 606.4 - 713.3 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 664.3 | 619.2 - 720 | 619.9 - 708.6 | - |

## Why each action fired

- **WBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
