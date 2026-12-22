# StarPool monitor run

- Run at: 2026-12-22T13:06:36+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 14
- IN RANGE (silent): 6
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 1
  - deferred: ANTc / USDC
- Pools that failed: 1
  - WBTC / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | IN RANGE | 1,464 | 1,423 - 1,546 | 1,393 - 1,535 | - |
| cbBTC / WETH | Base | IN RANGE | 4.515e+04 | 4.365e+04 - 4.736e+04 | 4.324e+04 - 4.706e+04 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.517e+04 | 4.317e+04 - 4.8e+04 | 4.281e+04 - 4.752e+04 | 1661 |
| cbBTC / USDC | Base | RE-RANGE | 4.517e+04 | 4.338e+04 - 4.774e+04 | 4.302e+04 - 4.732e+04 | 1662 |
| LINK / WETH | Ethereum | IN RANGE | 7.614 | 7.343 - 7.904 | 7.318 - 7.909 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,464 | 1,413 - 1,540 | 1,391 - 1,537 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9952 | 0.9731 - 1.021 | 0.9636 - 1.027 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,465 | 1,406 - 1,549 | 1,395 - 1,534 | 1663 |
| WETH / DAI | Ethereum | RE-RANGE | 1,464 | 1,414 - 1,533 | 1,403 - 1,525 | 1664 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.525e+04 | 4.346e+04 - 4.769e+04 | 4.318e+04 - 4.732e+04 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.518e+04 | 4.378e+04 - 4.722e+04 | 4.346e+04 - 4.69e+04 | 1665 |
| WETH / USDC | Ethereum | RE-RANGE | 1,464 | 1,406 - 1,548 | 1,395 - 1,534 | 1666 |
| WETH / USDT | Ethereum | RE-RANGE | 1,465 | 1,404 - 1,542 | 1,396 - 1,533 | 1667 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.53e+04 | 4.364e+04 - 4.735e+04 | 4.346e+04 - 4.713e+04 | 1668 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.36 | 87.97 - 95.55 | 87.56 - 95.16 | 1669 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.56e+04 | 4.397e+04 - 4.718e+04 | 4.398e+04 - 4.722e+04 | 1670 |
| NVDAc / WETH | Base | RE-RANGE | 133.8 | 128.5 - 141.8 | 127.1 - 140.6 | 1671 |
| NVDAc / USDC | Base | RE-RANGE | 134.1 | 127.8 - 141.6 | 126.9 - 141.2 | 1672 |
| ANTc / USDC | Base | RE-RANGE (deferred) | 142.3 | 129 - 159 | 127.2 - 157.5 | - |
| cbZEC / USDC | Base | IN RANGE | 618.9 | 561 - 662.7 | 564 - 673.8 | - |

## Why each action fired

- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **NVDAc / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
