# StarPool monitor run

- Run at: 2026-12-23T01:13:08+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 19
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 3
  - deferred: cbZEC / WETH, NVDAc / USDC, ANTc / USDC
- Pools that failed: 4
  - LINK / WETH: sendPhoto failed: Bad Gateway (HTTP 502)
  - WBTC / USDT: sendPhoto failed: Bad Gateway (HTTP 502)
  - WETH / USDC: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))
  - AAVE / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / WETH | Base | RE-RANGE | 4.75e+04 | 4.557e+04 - 5.109e+04 | 4.487e+04 - 5.013e+04 | 1723 |
| cbBTC / USDC | Base | RE-RANGE | 4.742e+04 | 4.579e+04 - 5.094e+04 | 4.501e+04 - 4.984e+04 | 1724 |
| WETH / USDT | Ethereum | RE-RANGE | 1,527 | 1,470 - 1,634 | 1,449 - 1,606 | 1725 |
| LINK / WETH | Ethereum | RE-RANGE | 7.75 | 7.691 - 8.405 | 7.39 - 8.111 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.743e+04 | 4.62e+04 - 5.065e+04 | 4.534e+04 - 4.953e+04 | - |
| WBTC / WETH | Ethereum | RE-RANGE | 4.762e+04 | 4.678e+04 - 5.115e+04 | 4.561e+04 - 4.964e+04 | 1726 |
| WETH / USDC | Ethereum | RE-RANGE | 1,528 | 1,471 - 1,634 | 1,448 - 1,607 | 1727 |
| USDC / USDT | Ethereum | IN RANGE | 1.001 | 0.9731 - 1.021 | 0.9724 - 1.029 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.79e+04 | 4.574e+04 - 5.055e+04 | 4.565e+04 - 5.016e+04 | 1728 |
| WETH / USDC | Ethereum | RE-RANGE | 1,527 | 1,471 - 1,632 | 1,449 - 1,606 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,529 | 1,478 - 1,622 | 1,458 - 1,599 | 1729 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.742e+04 | 4.591e+04 - 5.061e+04 | 4.513e+04 - 4.972e+04 | 1730 |
| AAVE / WETH | Ethereum | RE-RANGE | 92.14 | 89.64 - 98.7 | 87.82 - 96.46 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,529 | 1,471 - 1,630 | 1,452 - 1,605 | 1731 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.741e+04 | 4.575e+04 - 5.095e+04 | 4.492e+04 - 4.991e+04 | 1732 |
| WETH / USDC | Ethereum | RE-RANGE | 1,526 | 1,465 - 1,638 | 1,443 - 1,610 | 1733 |
| NVDAc / WETH | Base | RE-RANGE | 136.1 | 129.1 - 142.6 | 129.3 - 142.8 | 1734 |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 749.3 | 727.8 - 880.1 | 655.7 - 843 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 134.6 | 127.1 - 143.4 | 126.5 - 142.7 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 140.3 | 124.1 - 154.6 | 125.2 - 155.4 | - |

## Why each action fired

- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **LINK / WETH** - price within 20% of width of lower edge (0.76%)
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
