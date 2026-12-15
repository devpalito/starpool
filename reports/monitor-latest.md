# StarPool monitor run

- Run at: 2026-12-15T01:50:04+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 16
- IN RANGE (silent): 4
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 4
  - deferred: NVDAc / WETH, NVDAc / USDC, cbZEC / WETH, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| LINK / WETH | Ethereum | IN RANGE | 6.854 | 6.737 - 7.216 | 6.625 - 7.083 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.557e+04 | 4.318e+04 - 4.799e+04 | 4.32e+04 - 4.793e+04 | 600 |
| ADI / USDC | Ethereum | IN RANGE | 6.939 | 6.769 - 7.135 | 6.737 - 7.141 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,391 | 1,323 - 1,440 | 1,336 - 1,446 | 601 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.555e+04 | 4.398e+04 - 4.709e+04 | 4.414e+04 - 4.696e+04 | 602 |
| USDC / USDT | Ethereum | IN RANGE | 0.998 | 0.9731 - 1.021 | 0.9718 - 1.024 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.557e+04 | 4.458e+04 - 4.817e+04 | 4.365e+04 - 4.748e+04 | - |
| WBTC / WETH | Ethereum | RE-RANGE | 4.549e+04 | 4.507e+04 - 4.783e+04 | 4.398e+04 - 4.701e+04 | 603 |
| cbBTC / WETH | Base | RE-RANGE | 4.555e+04 | 4.398e+04 - 4.681e+04 | 4.411e+04 - 4.7e+04 | 604 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.555e+04 | 4.399e+04 - 4.708e+04 | 4.411e+04 - 4.698e+04 | 605 |
| AAVE / WETH | Ethereum | RE-RANGE | 85.38 | 81.98 - 90.75 | 81.21 - 89.55 | 606 |
| WETH / USDC | Ethereum | RE-RANGE | 1,390 | 1,321 - 1,443 | 1,330 - 1,450 | 607 |
| UNI / WETH | Ethereum | RE-RANGE | 3.77 | 3.607 - 3.973 | 3.588 - 3.952 | 608 |
| WETH / DAI | Ethereum | RE-RANGE | 1,391 | 1,329 - 1,434 | 1,342 - 1,440 | 609 |
| WETH / USDC | Ethereum | RE-RANGE | 1,390 | 1,320 - 1,442 | 1,331 - 1,450 | 610 |
| WETH / USDT | Ethereum | RE-RANGE | 1,391 | 1,323 - 1,440 | 1,335 - 1,447 | 611 |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 123.7 | 118.4 - 128.6 | 118.9 - 128.5 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 124.2 | 117.9 - 129.5 | 118.5 - 129.9 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 634.6 | 590.5 - 670.8 | 596 - 673.3 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 123.5 | 112.6 - 133 | 113.2 - 133.8 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of lower edge (0.91%)
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
