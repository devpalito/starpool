# StarPool monitor run

- Run at: 2026-12-17T07:07:41+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: FLUID / WETH, MNT / USDe, NVDAc / WETH, NVDAc / USDC, ANTc / USDC, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.507e+04 | 4.216e+04 - 4.791e+04 | 4.215e+04 - 4.799e+04 | 928 |
| USDC / USDT | Ethereum | IN RANGE | 0.9975 | 0.9731 - 1.021 | 0.9696 - 1.025 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,405 | 1,287 - 1,449 | 1,331 - 1,480 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,406 | 1,333 - 1,464 | 1,339 - 1,473 | 929 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.508e+04 | 4.288e+04 - 4.743e+04 | 4.28e+04 - 4.737e+04 | 930 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.523e+04 | 4.284e+04 - 4.741e+04 | 4.294e+04 - 4.752e+04 | 931 |
| WETH / DAI | Ethereum | RE-RANGE | 1,404 | 1,335 - 1,461 | 1,341 - 1,467 | 932 |
| AAVE / WETH | Ethereum | RE-RANGE | 92.63 | 85.71 - 93.72 | 88.26 - 97 | 933 |
| cbBTC / WETH | Base | RE-RANGE | 4.492e+04 | 4.205e+04 - 4.729e+04 | 4.247e+04 - 4.736e+04 | 934 |
| WETH / USDT | Ethereum | RE-RANGE | 1,406 | 1,328 - 1,469 | 1,335 - 1,478 | 935 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.511e+04 | 4.243e+04 - 4.772e+04 | 4.245e+04 - 4.777e+04 | 936 |
| LINK / WETH | Ethereum | RE-RANGE | 7.36 | 6.895 - 7.669 | 6.942 - 7.779 | 937 |
| WETH / USDC | Ethereum | RE-RANGE | 1,405 | 1,321 - 1,472 | 1,328 - 1,481 | 938 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.516e+04 | 4.257e+04 - 4.72e+04 | 4.302e+04 - 4.73e+04 | 939 |
| FLUID / WETH | Ethereum | RE-RANGE (deferred) | 1.079 | 0.8962 - 1.152 | 0.9441 - 1.214 | - |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.1969 | 0.1667 - 0.2144 | 0.1723 - 0.2215 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 126.9 | 120.4 - 132.1 | 120.7 - 133.2 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 127.4 | 119.4 - 133.9 | 120 - 134.9 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 132.1 | 122.4 - 146.3 | 119.6 - 144.7 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 667.9 | 587.1 - 734.5 | 610.3 - 725.5 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **AAVE / WETH** - price within 20% of width of upper edge (1.18%); outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
