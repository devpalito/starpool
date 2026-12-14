# StarPool monitor run

- Run at: 2026-12-14T06:01:58+00:00
- Positions checked: 18
- NEW POSITION: 1
- RE-RANGE: 10
- IN RANGE (silent): 7
- Suppressed by 2h dedupe: 0
- Alerts sent: 10
- Alerts deferred by cap (12): 0
- Pools that failed: 1
  - AAVE / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| USDC / USDT | Ethereum | IN RANGE | 0.997 | 0.9731 - 1.021 | 0.9744 - 1.02 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,473 | 1,437 - 1,529 | 1,435 - 1,511 | - |
| ADI / USDC | Ethereum | IN RANGE | 6.977 | 6.754 - 7.139 | 6.785 - 7.168 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,473 | 1,430 - 1,506 | 1,434 - 1,511 | - |
| cbBTC / WETH | Base | IN RANGE | 4.727e+04 | 4.64e+04 - 4.922e+04 | 4.597e+04 - 4.857e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.732e+04 | 4.542e+04 - 4.961e+04 | 4.518e+04 - 4.946e+04 | 504 |
| LINK / WETH | Ethereum | IN RANGE | 7.283 | 6.98 - 7.472 | 7.091 - 7.474 | - |
| AAVE / WETH | Ethereum | RE-RANGE | 90.51 | 86.38 - 94.35 | 86.42 - 94.61 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.734e+04 | 4.584e+04 - 4.99e+04 | 4.559e+04 - 4.909e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,473 | 1,433 - 1,503 | 1,437 - 1,510 | 505 |
| WBTC / WETH | Ethereum | NEW POSITION | 4.729e+04 | - | 4.599e+04 - 4.859e+04 | 506 |
| WETH / DAI | Ethereum | RE-RANGE | 1,473 | 1,439 - 1,503 | 1,442 - 1,504 | 507 |
| UNI / WETH | Ethereum | RE-RANGE | 3.992 | 3.831 - 4.148 | 3.83 - 4.154 | 508 |
| WETH / USDT | Ethereum | RE-RANGE | 1,473 | 1,440 - 1,516 | 1,438 - 1,509 | 509 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.741e+04 | 4.608e+04 - 4.862e+04 | 4.62e+04 - 4.861e+04 | 510 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.731e+04 | 4.642e+04 - 4.93e+04 | 4.608e+04 - 4.853e+04 | 511 |
| ANTc / USDC | Base | RE-RANGE | 116.4 | 110.4 - 126 | 109 - 123.7 | 512 |
| NVDAc / USDC | Base | RE-RANGE | 127.1 | 122.5 - 133.3 | 121.7 - 132.5 | 513 |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **ANTc / USDC** - outlook flipped bearish
- **NVDAc / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
