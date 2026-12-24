# StarPool monitor run

- Run at: 2026-12-24T11:01:50+00:00
- Positions checked: 16
- NEW POSITION: 0
- RE-RANGE: 13
- IN RANGE (silent): 3
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 1
  - deferred: USDm / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,568 | 1,493 - 1,638 | 1,497 - 1,640 | 1924 |
| cbBTC / WETH | Base | RE-RANGE | 4.825e+04 | 4.53e+04 - 5.076e+04 | 4.55e+04 - 5.101e+04 | 1925 |
| USDC / USDT | Ethereum | IN RANGE | 0.9969 | 0.9731 - 1.021 | 0.9705 - 1.023 | - |
| cbBTC / WETH | Base | IN RANGE | 4.86e+04 | 4.53e+04 - 5.024e+04 | 4.615e+04 - 5.105e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.82e+04 | 4.534e+04 - 5.061e+04 | 4.557e+04 - 5.083e+04 | 1926 |
| WETH / USDC | Ethereum | RE-RANGE | 1,569 | 1,492 - 1,640 | 1,495 - 1,643 | 1927 |
| WBTC / WETH | Ethereum | IN RANGE | 4.834e+04 | 4.514e+04 - 4.939e+04 | 4.609e+04 - 5.059e+04 | - |
| UNI / WETH | Ethereum | RE-RANGE | 4.48 | 4.291 - 4.796 | 4.228 - 4.733 | 1928 |
| WETH / USDT | Ethereum | RE-RANGE | 1,567 | 1,496 - 1,637 | 1,496 - 1,638 | 1929 |
| WETH / USDC | Ethereum | RE-RANGE | 1,567 | 1,493 - 1,640 | 1,494 - 1,641 | 1930 |
| WETH / DAI | Ethereum | RE-RANGE | 1,570 | 1,496 - 1,635 | 1,500 - 1,639 | 1931 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.818e+04 | 4.567e+04 - 5.049e+04 | 4.575e+04 - 5.062e+04 | 1932 |
| WETH / USDC | Ethereum | RE-RANGE | 1,567 | 1,458 - 1,605 | 1,493 - 1,641 | 1933 |
| AAVE / WETH | Ethereum | RE-RANGE | 94.4 | 89.24 - 99.23 | 89.22 - 99.58 | 1934 |
| ants / USDC | Base | RE-RANGE | 0.4205 | 0.4025 - 0.5025 | 0.3679 - 0.473 | 1935 |
| USDm / USDC | Base | RE-RANGE (deferred) | 0.9983 | 0.9697 - 1.023 | 0.9713 - 1.025 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **ants / USDC** - price within 20% of width of lower edge (4.26%); outlook flipped bearish
- **USDm / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
