# StarPool monitor run

- Run at: 2026-12-22T09:04:30+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 14
- IN RANGE (silent): 6
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 0
- Pools that failed: 2
  - WETH / USDC: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))
  - WBTC / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | IN RANGE | 1,471 | 1,423 - 1,546 | 1,401 - 1,541 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.542e+04 | 4.234e+04 - 4.724e+04 | 4.307e+04 - 4.777e+04 | 1637 |
| cbBTC / USDC | Base | RE-RANGE | 4.548e+04 | 4.253e+04 - 4.702e+04 | 4.33e+04 - 4.766e+04 | 1638 |
| LINK / WETH | Ethereum | IN RANGE | 7.542 | 7.343 - 7.904 | 7.262 - 7.822 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9994 | 0.9731 - 1.021 | 0.9683 - 1.031 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,474 | 1,413 - 1,540 | 1,401 - 1,548 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,473 | 1,383 - 1,525 | 1,403 - 1,544 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.549e+04 | 4.355e+04 - 4.637e+04 | 4.388e+04 - 4.71e+04 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,474 | 1,390 - 1,510 | 1,414 - 1,533 | 1639 |
| cbBTC / WETH | Base | RE-RANGE | 4.55e+04 | 4.369e+04 - 4.792e+04 | 4.365e+04 - 4.736e+04 | 1640 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.551e+04 | 4.256e+04 - 4.692e+04 | 4.344e+04 - 4.758e+04 | - |
| AAVE / WETH | Ethereum | RE-RANGE | 92.1 | 87.54 - 95.08 | 88.47 - 95.74 | 1641 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.55e+04 | 4.29e+04 - 4.663e+04 | 4.367e+04 - 4.733e+04 | 1642 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.547e+04 | 4.301e+04 - 4.653e+04 | 4.375e+04 - 4.718e+04 | 1643 |
| WETH / USDT | Ethereum | RE-RANGE | 1,472 | 1,381 - 1,519 | 1,404 - 1,541 | 1644 |
| WETH / USDC | Ethereum | RE-RANGE | 1,474 | 1,379 - 1,521 | 1,404 - 1,544 | 1645 |
| NVDAc / USDC | Base | RE-RANGE | 136.3 | 128.9 - 142.7 | 129.6 - 143 | 1646 |
| NVDAc / WETH | Base | RE-RANGE | 135.9 | 128.9 - 142.2 | 129.4 - 142.3 | 1647 |
| ANTc / USDC | Base | RE-RANGE | 148.6 | 132.3 - 162 | 133.8 - 163.4 | 1648 |
| cbZEC / USDC | Base | IN RANGE | 609.7 | 561 - 662.7 | 556.4 - 663.1 | - |

## Why each action fired

- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **NVDAc / USDC** - outlook flipped bearish
- **ANTc / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
