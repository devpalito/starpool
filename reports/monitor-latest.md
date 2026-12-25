# StarPool monitor run

- Run at: 2026-12-25T20:49:40+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 17
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: AAVE / WETH, WBTC / USDT, NVDAc / WETH, cbZEC / WETH, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,575 | 1,513 - 1,638 | 1,517 - 1,632 | 2133 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.941e+04 | 4.747e+04 - 5.136e+04 | 4.759e+04 - 5.122e+04 | 2134 |
| cbBTC / WETH | Base | RE-RANGE | 4.937e+04 | 4.675e+04 - 5.211e+04 | 4.687e+04 - 5.188e+04 | 2135 |
| WETH / USDT | Ethereum | RE-RANGE | 1,575 | 1,514 - 1,636 | 1,519 - 1,630 | 2136 |
| cbBTC / WETH | Base | IN RANGE | 4.895e+04 | 4.733e+04 - 5.158e+04 | 4.677e+04 - 5.113e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,573 | 1,509 - 1,641 | 1,512 - 1,633 | 2137 |
| USDC / USDT | Ethereum | IN RANGE | 1.004 | 0.9743 - 1.021 | 0.977 - 1.032 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,575 | 1,512 - 1,639 | 1,517 - 1,633 | 2138 |
| cbBTC / USDC | Base | RE-RANGE | 4.937e+04 | 4.688e+04 - 5.203e+04 | 4.697e+04 - 5.177e+04 | 2139 |
| WETH / USDC | Ethereum | RE-RANGE | 1,575 | 1,509 - 1,642 | 1,514 - 1,636 | 2140 |
| wstETH / WETH | Ethereum | RE-RANGE | 1,970 | 1,876 - 2,070 | 1,881 - 2,059 | 2141 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.931e+04 | 4.752e+04 - 5.141e+04 | 4.752e+04 - 5.111e+04 | 2142 |
| WETH / DAI | Ethereum | RE-RANGE | 1,575 | 1,513 - 1,638 | 1,517 - 1,633 | 2143 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.914e+04 | 4.729e+04 - 5.075e+04 | 4.751e+04 - 5.077e+04 | 2144 |
| AAVE / WETH | Ethereum | RE-RANGE (deferred) | 94.23 | 89.63 - 99.31 | 89.61 - 98.85 | - |
| WBTC / USDT | Ethereum | RE-RANGE (deferred) | 4.947e+04 | 4.766e+04 - 5.127e+04 | 4.766e+04 - 5.127e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 140 | 134.2 - 145 | 134.9 - 145.1 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 806.4 | 739.8 - 872.9 | 737.9 - 874.8 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 810.5 | 736.9 - 884.1 | 732.6 - 888.4 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **wstETH / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
