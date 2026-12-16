# StarPool monitor run

- Run at: 2026-12-16T16:52:21+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 19
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 7
  - deferred: WETH / USDC, FLUID / WETH, KCS / WETH, NVDAc / WETH, NVDAc / USDC, ANTc / USDC, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.258e+04 | 4.055e+04 - 4.624e+04 | 3.97e+04 - 4.546e+04 | 844 |
| WETH / USDC | Ethereum | RE-RANGE | 1,308 | 1,264 - 1,411 | 1,238 - 1,377 | 845 |
| USDC / USDT | Ethereum | IN RANGE | 0.998 | 0.9731 - 1.021 | 0.9674 - 1.029 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.27e+04 | 4.106e+04 - 4.562e+04 | 4.038e+04 - 4.503e+04 | 846 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.27e+04 | 4.128e+04 - 4.548e+04 | 4.04e+04 - 4.5e+04 | 847 |
| LINK / WETH | Ethereum | RE-RANGE | 6.696 | 6.539 - 7.225 | 6.344 - 7.048 | 848 |
| WETH / USDC | Ethereum | RE-RANGE | 1,308 | 1,261 - 1,416 | 1,231 - 1,386 | 849 |
| WETH / DAI | Ethereum | RE-RANGE | 1,307 | 1,275 - 1,403 | 1,239 - 1,375 | 850 |
| WETH / USDT | Ethereum | RE-RANGE | 1,308 | 1,265 - 1,414 | 1,234 - 1,381 | 851 |
| cbBTC / WETH | Base | RE-RANGE | 4.26e+04 | 4.102e+04 - 4.629e+04 | 4.006e+04 - 4.514e+04 | 852 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.273e+04 | 4.076e+04 - 4.618e+04 | 4.005e+04 - 4.542e+04 | 853 |
| AAVE / WETH | Ethereum | RE-RANGE | 84.01 | 80.44 - 88.69 | 80.05 - 87.98 | 854 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.267e+04 | 4.248e+04 - 4.657e+04 | 4.046e+04 - 4.489e+04 | 855 |
| WETH / USDC | Ethereum | RE-RANGE (deferred) | 1,311 | 1,255 - 1,420 | 1,228 - 1,395 | - |
| FLUID / WETH | Ethereum | RE-RANGE (deferred) | 0.9464 | 0.83 - 1.067 | 0.8281 - 1.065 | - |
| KCS / WETH | Ethereum | RE-RANGE (deferred) | 2.655 | 2.41 - 3.098 | 2.323 - 2.987 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 119.6 | 116.3 - 128 | 113.7 - 125.6 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 119.5 | 114 - 129.3 | 112.1 - 126.9 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 128.8 | 118.9 - 146.6 | 113.4 - 144.2 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 608.8 | 538.4 - 665.4 | 542.8 - 674.7 | - |

## Why each action fired

- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of lower edge (0.46%); outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **FLUID / WETH** - outlook flipped bearish
- **KCS / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
