# StarPool monitor run

- Run at: 2026-12-26T04:58:17+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 17
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: AAVE / WETH, WBTC / USDT, NVDAc / WETH, cbZEC / USDC, cbZEC / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,557 | 1,521 - 1,645 | 1,494 - 1,620 | 2181 |
| LINK / WETH | Ethereum | RE-RANGE | 7.766 | 7.733 - 8.339 | 7.44 - 8.092 | 2182 |
| cbBTC / WETH | Base | RE-RANGE | 4.894e+04 | 4.7e+04 - 5.246e+04 | 4.623e+04 - 5.166e+04 | 2183 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.887e+04 | 4.775e+04 - 5.166e+04 | 4.682e+04 - 5.091e+04 | 2184 |
| WETH / USDT | Ethereum | RE-RANGE | 1,558 | 1,523 - 1,642 | 1,498 - 1,618 | 2185 |
| WETH / USDC | Ethereum | RE-RANGE | 1,557 | 1,519 - 1,648 | 1,491 - 1,622 | 2186 |
| cbBTC / WETH | Base | IN RANGE | 4.886e+04 | 4.733e+04 - 5.158e+04 | 4.658e+04 - 5.115e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9984 | 0.9743 - 1.021 | 0.9705 - 1.026 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,556 | 1,520 - 1,643 | 1,493 - 1,619 | 2187 |
| WETH / DAI | Ethereum | RE-RANGE | 1,557 | 1,523 - 1,637 | 1,499 - 1,615 | 2188 |
| cbBTC / USDC | Base | RE-RANGE | 4.888e+04 | 4.71e+04 - 5.23e+04 | 4.624e+04 - 5.151e+04 | 2189 |
| WETH / USDC | Ethereum | RE-RANGE | 1,557 | 1,517 - 1,645 | 1,492 - 1,621 | 2190 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.867e+04 | 4.771e+04 - 5.121e+04 | 4.684e+04 - 5.049e+04 | 2191 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.879e+04 | 4.778e+04 - 5.161e+04 | 4.676e+04 - 5.082e+04 | 2192 |
| AAVE / WETH | Ethereum | RE-RANGE (deferred) | 92.92 | 90.48 - 99.62 | 88.2 - 97.64 | - |
| WBTC / USDT | Ethereum | RE-RANGE (deferred) | 4.896e+04 | 4.811e+04 - 5.164e+04 | 4.71e+04 - 5.082e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 139.9 | 136.1 - 145.9 | 135 - 144.7 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 786.3 | 734.9 - 880.1 | 715.1 - 857.5 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 789.6 | 739.9 - 872.8 | 724.7 - 854.5 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **LINK / WETH** - price within 20% of width of lower edge (0.42%)
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
