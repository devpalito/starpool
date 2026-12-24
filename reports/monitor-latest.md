# StarPool monitor run

- Run at: 2026-12-24T18:58:46+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 17
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: WBTC / WETH, ants / USDC, NVDAc / WETH, cbZEC / WETH, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / WETH | Base | IN RANGE | 4.857e+04 | 4.708e+04 - 5.262e+04 | 4.574e+04 - 5.139e+04 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,542 | 1,519 - 1,645 | 1,475 - 1,610 | 1974 |
| USDC / USDT | Ethereum | IN RANGE | 0.9964 | 0.9731 - 1.021 | 0.9706 - 1.022 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.864e+04 | 4.701e+04 - 5.24e+04 | 4.59e+04 - 5.138e+04 | 1975 |
| WETH / USDC | Ethereum | RE-RANGE | 1,542 | 1,515 - 1,651 | 1,469 - 1,616 | 1976 |
| LINK / WETH | Ethereum | RE-RANGE | 7.861 | 7.312 - 7.98 | 7.505 - 8.217 | 1977 |
| WETH / USDC | Ethereum | RE-RANGE | 1,544 | 1,494 - 1,641 | 1,475 - 1,614 | 1978 |
| WETH / USDC | Ethereum | RE-RANGE | 1,544 | 1,515 - 1,646 | 1,474 - 1,615 | 1979 |
| WETH / USDT | Ethereum | RE-RANGE | 1,544 | 1,518 - 1,647 | 1,475 - 1,613 | 1980 |
| UNI / WETH | Ethereum | RE-RANGE | 4.426 | 4.25 - 4.73 | 4.19 - 4.663 | 1981 |
| cbBTC / WETH | Base | RE-RANGE | 4.883e+04 | 4.739e+04 - 5.232e+04 | 4.637e+04 - 5.13e+04 | 1982 |
| WETH / DAI | Ethereum | RE-RANGE | 1,544 | 1,521 - 1,644 | 1,477 - 1,611 | 1983 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.86e+04 | 4.731e+04 - 5.215e+04 | 4.608e+04 - 5.111e+04 | 1984 |
| AAVE / WETH | Ethereum | RE-RANGE | 93.59 | 90.33 - 100.2 | 88.42 - 98.76 | 1985 |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.886e+04 | 4.656e+04 - 5.08e+04 | 4.66e+04 - 5.111e+04 | - |
| ants / USDC | Base | RE-RANGE (deferred) | 0.4633 | 0.3943 - 0.507 | 0.4054 - 0.5212 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 141.6 | 128.6 - 141.9 | 135.4 - 147.8 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 759.8 | 655.2 - 836 | 664.8 - 854.8 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 757.7 | 610.3 - 784.7 | 663 - 852.4 | - |

## Why each action fired

- **WETH / USDT** - price within 20% of width of lower edge (1.50%); outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / DAI** - price within 20% of width of lower edge (1.50%); outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
