# StarPool monitor run

- Run at: 2026-12-24T15:01:23+00:00
- Positions checked: 16
- NEW POSITION: 0
- RE-RANGE: 12
- IN RANGE (silent): 4
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 0

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,575 | 1,499 - 1,637 | 1,513 - 1,637 | 1950 |
| WETH / USDC | Ethereum | IN RANGE | 1,573 | 1,494 - 1,641 | 1,509 - 1,638 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.895e+04 | 4.587e+04 - 5.099e+04 | 4.63e+04 - 5.159e+04 | 1951 |
| cbBTC / WETH | Base | IN RANGE | 4.897e+04 | 4.53e+04 - 5.024e+04 | 4.661e+04 - 5.133e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9982 | 0.9731 - 1.021 | 0.9715 - 1.025 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.899e+04 | 4.604e+04 - 5.096e+04 | 4.642e+04 - 5.156e+04 | 1952 |
| WETH / USDC | Ethereum | RE-RANGE | 1,572 | 1,501 - 1,633 | 1,505 - 1,639 | 1953 |
| WBTC / WETH | Ethereum | IN RANGE | 4.903e+04 | 4.656e+04 - 5.08e+04 | 4.687e+04 - 5.119e+04 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,572 | 1,506 - 1,630 | 1,509 - 1,635 | 1954 |
| WETH / USDC | Ethereum | RE-RANGE | 1,574 | 1,508 - 1,638 | 1,509 - 1,640 | 1955 |
| UNI / WETH | Ethereum | RE-RANGE | 4.439 | 4.249 - 4.723 | 4.198 - 4.681 | 1956 |
| WETH / DAI | Ethereum | RE-RANGE | 1,572 | 1,507 - 1,629 | 1,511 - 1,633 | 1957 |
| AAVE / WETH | Ethereum | RE-RANGE | 94.37 | 89.99 - 99.65 | 89.59 - 99.15 | 1958 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.896e+04 | 4.621e+04 - 5.069e+04 | 4.664e+04 - 5.129e+04 | 1959 |
| ants / USDC | Base | RE-RANGE | 0.4729 | 0.3834 - 0.4929 | 0.4138 - 0.532 | 1960 |
| USDm / USDC | Base | RE-RANGE | 1.002 | 0.9733 - 1.025 | 0.9749 - 1.028 | 1961 |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **ants / USDC** - price within 20% of width of upper edge (4.23%); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
