# StarPool monitor run

- Run at: 2026-12-17T01:06:46+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: WBTC / WETH, WETH / USDC, FLUID / WETH, NVDAc / WETH, NVDAc / USDC, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.433e+04 | 4.124e+04 - 4.708e+04 | 4.136e+04 - 4.729e+04 | 892 |
| WETH / USDC | Ethereum | RE-RANGE | 1,369 | 1,283 - 1,430 | 1,297 - 1,442 | 893 |
| USDC / USDT | Ethereum | IN RANGE | 0.9958 | 0.9731 - 1.021 | 0.9666 - 1.025 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.445e+04 | 4.176e+04 - 4.661e+04 | 4.204e+04 - 4.686e+04 | 894 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.445e+04 | 4.176e+04 - 4.653e+04 | 4.207e+04 - 4.683e+04 | 895 |
| LINK / WETH | Ethereum | RE-RANGE | 6.989 | 6.548 - 7.276 | 6.638 - 7.341 | 896 |
| WETH / DAI | Ethereum | RE-RANGE | 1,369 | 1,285 - 1,433 | 1,298 - 1,440 | 897 |
| cbBTC / WETH | Base | RE-RANGE | 4.384e+04 | 4.152e+04 - 4.664e+04 | 4.128e+04 - 4.639e+04 | 898 |
| UNI / WETH | Ethereum | RE-RANGE | 3.853 | 3.598 - 4.015 | 3.647 - 4.06 | 899 |
| WETH / USDC | Ethereum | RE-RANGE | 1,368 | 1,276 - 1,440 | 1,287 - 1,449 | 900 |
| AAVE / WETH | Ethereum | RE-RANGE | 87.55 | 81.35 - 89 | 83.5 - 91.6 | 901 |
| WETH / USDT | Ethereum | RE-RANGE | 1,371 | 1,277 - 1,436 | 1,293 - 1,449 | 902 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.414e+04 | 4.135e+04 - 4.689e+04 | 4.137e+04 - 4.691e+04 | 903 |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.429e+04 | 4.183e+04 - 4.639e+04 | 4.207e+04 - 4.65e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE (deferred) | 1,369 | 1,272 - 1,444 | 1,285 - 1,453 | - |
| FLUID / WETH | Ethereum | RE-RANGE (deferred) | 0.9513 | 0.8281 - 1.065 | 0.8324 - 1.07 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 124.7 | 117.8 - 130.6 | 118.6 - 130.7 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 124.7 | 116.8 - 132.3 | 117.1 - 132.2 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 130.4 | 119.1 - 147 | 117.2 - 143.6 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **AAVE / WETH** - price within 20% of width of upper edge (1.65%); outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
