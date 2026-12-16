# StarPool monitor run

- Run at: 2026-12-16T01:25:47+00:00
- Positions checked: 20
- NEW POSITION: 1
- RE-RANGE: 17
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: SHFL / USDC, KCS / WETH, NVDAc / WETH, ANTc / USDC, cbZEC / WETH, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| LINK / WETH | Ethereum | IN RANGE | 6.932 | 6.63 - 7.258 | 6.63 - 7.235 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.476e+04 | 4.179e+04 - 4.698e+04 | 4.213e+04 - 4.739e+04 | 741 |
| WETH / USDC | Ethereum | RE-RANGE | 1,386 | 1,331 - 1,448 | 1,323 - 1,449 | 742 |
| USDC / USDT | Ethereum | IN RANGE | 1.002 | 0.9731 - 1.021 | 0.9744 - 1.031 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.447e+04 | 4.266e+04 - 4.626e+04 | 4.256e+04 - 4.639e+04 | 743 |
| AAVE / WETH | Ethereum | RE-RANGE | 85.83 | 82.41 - 89.45 | 82.48 - 89.17 | 744 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.447e+04 | 4.227e+04 - 4.668e+04 | 4.239e+04 - 4.654e+04 | 745 |
| cbBTC / WETH | Base | RE-RANGE | 4.431e+04 | 4.245e+04 - 4.654e+04 | 4.222e+04 - 4.64e+04 | 746 |
| WETH / DAI | Ethereum | RE-RANGE | 1,385 | 1,333 - 1,446 | 1,326 - 1,444 | 747 |
| WETH / USDT | Ethereum | RE-RANGE | 1,386 | 1,324 - 1,451 | 1,320 - 1,452 | 748 |
| WETH / USDC | Ethereum | RE-RANGE | 1,388 | 1,318 - 1,454 | 1,317 - 1,458 | 749 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.447e+04 | 4.22e+04 - 4.675e+04 | 4.211e+04 - 4.682e+04 | 750 |
| WETH / USDC | Ethereum | RE-RANGE | 1,387 | 1,314 - 1,457 | 1,314 - 1,460 | 751 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.435e+04 | 4.266e+04 - 4.668e+04 | 4.239e+04 - 4.631e+04 | 752 |
| SHFL / USDC | Ethereum | RE-RANGE (deferred) | 0.2867 | 0.2534 - 0.3257 | 0.2508 - 0.3225 | - |
| KCS / WETH | Ethereum | NEW POSITION (deferred) | 2.666 | - | 2.332 - 2.999 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 117.8 | 114 - 124.9 | 112.5 - 123.1 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 129.6 | 118.6 - 145.1 | 116.8 - 142.5 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 614.3 | 590.6 - 681.5 | 563.2 - 665.3 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 614.5 | 642.3 - 727.2 | 555.6 - 673.3 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **cbZEC / USDC** - price below lower edge (614.5 vs 642.3-727.2); volatility regime shift: ATR 3.94% vs 2.47% at open (1.6x)

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
