# StarPool monitor run

- Run at: 2026-12-24T16:57:40+00:00
- Positions checked: 17
- NEW POSITION: 0
- RE-RANGE: 14
- IN RANGE (silent): 3
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 2
  - deferred: ants / USDC, NVDAc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,582 | 1,513 - 1,637 | 1,519 - 1,645 | 1962 |
| WETH / USDC | Ethereum | IN RANGE | 1,580 | 1,494 - 1,641 | 1,514 - 1,646 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.985e+04 | 4.53e+04 - 5.024e+04 | 4.739e+04 - 5.232e+04 | 1963 |
| cbBTC / WETH | Base | RE-RANGE | 4.985e+04 | 4.63e+04 - 5.159e+04 | 4.708e+04 - 5.262e+04 | 1964 |
| USDC / USDT | Ethereum | IN RANGE | 0.9962 | 0.9731 - 1.021 | 0.9695 - 1.023 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.971e+04 | 4.642e+04 - 5.156e+04 | 4.701e+04 - 5.24e+04 | 1965 |
| WETH / USDC | Ethereum | RE-RANGE | 1,583 | 1,505 - 1,639 | 1,515 - 1,651 | 1966 |
| WBTC / WETH | Ethereum | IN RANGE | 4.983e+04 | 4.656e+04 - 5.08e+04 | 4.757e+04 - 5.21e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,580 | 1,509 - 1,640 | 1,515 - 1,646 | 1967 |
| WETH / DAI | Ethereum | RE-RANGE | 1,582 | 1,511 - 1,633 | 1,521 - 1,644 | 1968 |
| UNI / WETH | Ethereum | RE-RANGE | 4.49 | 4.198 - 4.681 | 4.25 - 4.73 | 1969 |
| WETH / USDT | Ethereum | RE-RANGE | 1,582 | 1,509 - 1,635 | 1,518 - 1,647 | 1970 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.973e+04 | 4.664e+04 - 5.129e+04 | 4.731e+04 - 5.215e+04 | 1971 |
| AAVE / WETH | Ethereum | RE-RANGE | 95.27 | 89.59 - 99.15 | 90.33 - 100.2 | 1972 |
| USDm / USDC | Base | RE-RANGE | 0.9969 | 0.9749 - 1.028 | 0.969 - 1.025 | 1973 |
| ants / USDC | Base | RE-RANGE (deferred) | 0.4506 | 0.4138 - 0.532 | 0.3943 - 0.507 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 143.3 | 132.8 - 148.5 | 135 - 151.5 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - price within 20% of width of upper edge (0.78%)
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **USDm / USDC** - outlook flipped bearish
- **ants / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
