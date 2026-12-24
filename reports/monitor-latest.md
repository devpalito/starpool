# StarPool monitor run

- Run at: 2026-12-24T09:04:41+00:00
- Positions checked: 16
- NEW POSITION: 0
- RE-RANGE: 12
- IN RANGE (silent): 4
- Suppressed by 2h dedupe: 0
- Alerts sent: 11
- Alerts deferred by cap (12): 0
- Pools that failed: 1
  - AAVE / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,565 | 1,466 - 1,614 | 1,493 - 1,638 | 1913 |
| WETH / USDC | Ethereum | RE-RANGE | 1,566 | 1,449 - 1,592 | 1,493 - 1,640 | 1914 |
| cbBTC / WETH | Base | RE-RANGE | 4.803e+04 | 4.475e+04 - 5.05e+04 | 4.53e+04 - 5.076e+04 | 1915 |
| USDC / USDT | Ethereum | IN RANGE | 0.9985 | 0.9731 - 1.021 | 0.9724 - 1.024 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,566 | 1,458 - 1,605 | 1,492 - 1,640 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.798e+04 | 4.491e+04 - 5.04e+04 | 4.534e+04 - 5.061e+04 | 1916 |
| cbBTC / WETH | Base | IN RANGE | 4.792e+04 | 4.53e+04 - 5.024e+04 | 4.554e+04 - 5.03e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,566 | 1,462 - 1,616 | 1,492 - 1,640 | 1917 |
| UNI / WETH | Ethereum | RE-RANGE | 4.543 | 4.174 - 4.68 | 4.291 - 4.796 | 1918 |
| WBTC / WETH | Ethereum | IN RANGE | 4.8e+04 | 4.514e+04 - 4.939e+04 | 4.58e+04 - 5.021e+04 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,567 | 1,465 - 1,612 | 1,496 - 1,637 | 1919 |
| AAVE / WETH | Ethereum | RE-RANGE | 94.24 | 87.15 - 97.11 | 89.24 - 99.23 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,565 | 1,461 - 1,595 | 1,496 - 1,635 | 1920 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.808e+04 | 4.486e+04 - 4.962e+04 | 4.567e+04 - 5.049e+04 | 1921 |
| ants / USDC | Base | RE-RANGE | 0.4525 | 0.3788 - 0.4682 | 0.4025 - 0.5025 | 1922 |
| USDm / USDC | Base | RE-RANGE | 0.9962 | 0.9759 - 1.029 | 0.9697 - 1.023 | 1923 |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of upper edge (1.67%)
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **ants / USDC** - price within 20% of width of upper edge (3.46%); outlook flipped bearish
- **USDm / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
