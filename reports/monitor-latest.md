# StarPool monitor run

- Run at: 2026-12-17T04:58:05+00:00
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
| cbBTC / USDC | Base | RE-RANGE | 4.503e+04 | 4.173e+04 - 4.784e+04 | 4.216e+04 - 4.791e+04 | 916 |
| USDC / USDT | Ethereum | IN RANGE | 0.998 | 0.9731 - 1.021 | 0.9704 - 1.026 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,397 | 1,287 - 1,449 | 1,324 - 1,470 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,398 | 1,315 - 1,468 | 1,333 - 1,464 | 917 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.515e+04 | 4.224e+04 - 4.726e+04 | 4.288e+04 - 4.743e+04 | 918 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.513e+04 | 4.229e+04 - 4.721e+04 | 4.284e+04 - 4.741e+04 | 919 |
| WETH / DAI | Ethereum | RE-RANGE | 1,398 | 1,317 - 1,463 | 1,335 - 1,461 | 920 |
| AAVE / WETH | Ethereum | RE-RANGE | 89.72 | 85 - 93.83 | 85.71 - 93.72 | 921 |
| cbBTC / WETH | Base | RE-RANGE | 4.467e+04 | 4.215e+04 - 4.748e+04 | 4.205e+04 - 4.729e+04 | 922 |
| LINK / WETH | Ethereum | RE-RANGE | 7.282 | 6.748 - 7.484 | 6.895 - 7.669 | 923 |
| WETH / USDT | Ethereum | RE-RANGE | 1,399 | 1,308 - 1,473 | 1,328 - 1,469 | 924 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.508e+04 | 4.196e+04 - 4.776e+04 | 4.243e+04 - 4.772e+04 | 925 |
| WETH / USDC | Ethereum | RE-RANGE | 1,397 | 1,302 - 1,477 | 1,321 - 1,472 | 926 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.489e+04 | 4.245e+04 - 4.712e+04 | 4.257e+04 - 4.72e+04 | 927 |
| FLUID / WETH | Ethereum | RE-RANGE (deferred) | 1.024 | 0.889 - 1.143 | 0.8962 - 1.152 | - |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.1905 | 0.2164 - 0.2436 | 0.1667 - 0.2144 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 126.3 | 120.1 - 132.9 | 120.4 - 132.1 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 126.7 | 118.5 - 133.7 | 119.4 - 133.9 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 134.4 | 120.8 - 147.4 | 122.4 - 146.3 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 660.8 | 587.1 - 734.5 | 587.1 - 734.5 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **MNT / USDe** - price below lower edge (0.1905 vs 0.2164-0.2436); volatility regime shift: ATR 6.06% vs 2.65% at open (2.3x); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
