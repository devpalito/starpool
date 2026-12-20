# StarPool monitor run

- Run at: 2026-12-20T17:06:19+00:00
- Positions checked: 18
- NEW POSITION: 0
- RE-RANGE: 10
- IN RANGE (silent): 8
- Suppressed by 2h dedupe: 0
- Alerts sent: 9
- Alerts deferred by cap (12): 0
- Pools that failed: 1
  - WETH / USDC: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,543 | 1,488 - 1,636 | 1,472 - 1,614 | - |
| WETH / DAI | Ethereum | IN RANGE | 1,539 | 1,488 - 1,613 | 1,477 - 1,601 | - |
| LINK / WETH | Ethereum | IN RANGE | 7.897 | 7.571 - 8.153 | 7.583 - 8.21 | - |
| ADI / USDC | Ethereum | IN RANGE | 6.936 | 6.769 - 7.135 | 6.77 - 7.102 | - |
| cbBTC / WETH | Base | IN RANGE | 4.64e+04 | 4.453e+04 - 4.897e+04 | 4.429e+04 - 4.852e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.656e+04 | 4.354e+04 - 4.879e+04 | 4.406e+04 - 4.906e+04 | 1402 |
| WETH / USDC | Ethereum | RE-RANGE | 1,543 | 1,454 - 1,599 | 1,473 - 1,613 | 1403 |
| WBTC / WETH | Ethereum | IN RANGE | 4.62e+04 | 4.536e+04 - 4.93e+04 | 4.456e+04 - 4.783e+04 | - |
| AAVE / WETH | Ethereum | IN RANGE | 95.28 | 90.91 - 99.23 | 90.67 - 99.89 | - |
| USDC / USDT | Ethereum | IN RANGE | 1.004 | 0.9731 - 1.021 | 0.9681 - 1.039 | - |
| UNI / WETH | Ethereum | RE-RANGE | 4.448 | 4.216 - 4.704 | 4.207 - 4.688 | 1404 |
| WETH / USDC | Ethereum | RE-RANGE | 1,543 | 1,453 - 1,598 | 1,471 - 1,615 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,539 | 1,477 - 1,626 | 1,471 - 1,607 | 1405 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.671e+04 | 4.455e+04 - 4.854e+04 | 4.482e+04 - 4.861e+04 | 1406 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.673e+04 | 4.457e+04 - 4.837e+04 | 4.463e+04 - 4.883e+04 | 1407 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.677e+04 | 4.47e+04 - 4.875e+04 | 4.499e+04 - 4.855e+04 | 1408 |
| NVDAc / WETH | Base | RE-RANGE | 139.5 | 134.7 - 145.8 | 134.2 - 144.9 | 1409 |
| ANTc / USDC | Base | RE-RANGE | 149.7 | 134.4 - 166.2 | 134.3 - 165 | 1410 |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **ANTc / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
