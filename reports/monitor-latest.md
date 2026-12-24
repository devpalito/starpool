# StarPool monitor run

- Run at: 2026-12-24T13:07:25+00:00
- Positions checked: 17
- NEW POSITION: 0
- RE-RANGE: 14
- IN RANGE (silent): 3
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 2
  - deferred: USDm / USDC, cbZEC / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,568 | 1,497 - 1,640 | 1,499 - 1,637 | 1936 |
| WETH / USDC | Ethereum | IN RANGE | 1,574 | 1,494 - 1,641 | 1,509 - 1,638 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.843e+04 | 4.55e+04 - 5.101e+04 | 4.587e+04 - 5.099e+04 | 1937 |
| USDC / USDT | Ethereum | IN RANGE | 1.004 | 0.9731 - 1.021 | 0.9786 - 1.03 | - |
| cbBTC / WETH | Base | IN RANGE | 4.83e+04 | 4.53e+04 - 5.024e+04 | 4.585e+04 - 5.075e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.85e+04 | 4.557e+04 - 5.083e+04 | 4.604e+04 - 5.096e+04 | 1938 |
| WETH / USDC | Ethereum | RE-RANGE | 1,567 | 1,495 - 1,643 | 1,501 - 1,633 | 1939 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.868e+04 | 4.514e+04 - 4.939e+04 | 4.656e+04 - 5.08e+04 | 1940 |
| UNI / WETH | Ethereum | RE-RANGE | 4.486 | 4.228 - 4.733 | 4.249 - 4.723 | 1941 |
| WETH / USDC | Ethereum | RE-RANGE | 1,573 | 1,493 - 1,641 | 1,508 - 1,638 | 1942 |
| WETH / USDT | Ethereum | RE-RANGE | 1,568 | 1,496 - 1,638 | 1,506 - 1,630 | 1943 |
| WETH / DAI | Ethereum | RE-RANGE | 1,568 | 1,500 - 1,639 | 1,507 - 1,629 | 1944 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.845e+04 | 4.575e+04 - 5.062e+04 | 4.621e+04 - 5.069e+04 | 1945 |
| AAVE / WETH | Ethereum | RE-RANGE | 94.82 | 89.22 - 99.58 | 89.99 - 99.65 | 1946 |
| ants / USDC | Base | RE-RANGE | 0.4382 | 0.3679 - 0.473 | 0.3834 - 0.4929 | 1947 |
| USDm / USDC | Base | RE-RANGE (deferred) | 0.9992 | 0.9713 - 1.025 | 0.9733 - 1.025 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 745.6 | 617.3 - 788.2 | 655.2 - 836 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of upper edge (1.44%)
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **ants / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
