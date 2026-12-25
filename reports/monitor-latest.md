# StarPool monitor run

- Run at: 2026-12-25T22:51:05+00:00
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
| WETH / USDT | Ethereum | RE-RANGE | 1,590 | 1,517 - 1,632 | 1,527 - 1,653 | 2145 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.981e+04 | 4.759e+04 - 5.122e+04 | 4.786e+04 - 5.175e+04 | 2146 |
| cbBTC / WETH | Base | RE-RANGE | 4.991e+04 | 4.687e+04 - 5.188e+04 | 4.725e+04 - 5.256e+04 | 2147 |
| cbBTC / WETH | Base | IN RANGE | 4.975e+04 | 4.733e+04 - 5.158e+04 | 4.748e+04 - 5.201e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,590 | 1,512 - 1,633 | 1,525 - 1,656 | 2148 |
| WETH / USDT | Ethereum | RE-RANGE | 1,590 | 1,519 - 1,630 | 1,530 - 1,651 | 2149 |
| USDC / USDT | Ethereum | IN RANGE | 0.998 | 0.9743 - 1.021 | 0.9696 - 1.026 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.989e+04 | 4.697e+04 - 5.177e+04 | 4.732e+04 - 5.247e+04 | 2150 |
| WETH / USDC | Ethereum | RE-RANGE | 1,591 | 1,517 - 1,633 | 1,528 - 1,653 | 2151 |
| WETH / USDC | Ethereum | RE-RANGE | 1,590 | 1,514 - 1,636 | 1,526 - 1,655 | 2152 |
| WETH / DAI | Ethereum | RE-RANGE | 1,597 | 1,517 - 1,633 | 1,535 - 1,659 | 2153 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.982e+04 | 4.751e+04 - 5.077e+04 | 4.81e+04 - 5.155e+04 | 2154 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.988e+04 | 4.752e+04 - 5.111e+04 | 4.796e+04 - 5.179e+04 | 2155 |
| UNI / WETH | Ethereum | RE-RANGE | 4.465 | 4.19 - 4.663 | 4.247 - 4.683 | 2156 |
| AAVE / WETH | Ethereum | RE-RANGE (deferred) | 94.22 | 89.61 - 98.85 | 89.51 - 98.92 | - |
| WBTC / USDT | Ethereum | RE-RANGE (deferred) | 4.988e+04 | 4.766e+04 - 5.127e+04 | 4.811e+04 - 5.164e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 140.4 | 134.9 - 145.1 | 135 - 145.9 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 813.3 | 737.9 - 874.8 | 748.1 - 878.4 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 810 | 732.6 - 888.4 | 735.4 - 884.6 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
