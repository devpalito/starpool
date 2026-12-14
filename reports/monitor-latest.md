# StarPool monitor run

- Run at: 2026-12-14T23:36:39+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 15
- IN RANGE (silent): 5
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 3
  - deferred: NVDAc / USDC, ANTc / USDC, cbZEC / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | RE-RANGE | 1,381 | 1,371 - 1,478 | 1,320 - 1,442 | 588 |
| ADI / USDC | Ethereum | IN RANGE | 6.947 | 6.769 - 7.135 | 6.745 - 7.148 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.558e+04 | 4.423e+04 - 4.877e+04 | 4.318e+04 - 4.799e+04 | 589 |
| WETH / DAI | Ethereum | RE-RANGE | 1,381 | 1,382 - 1,468 | 1,329 - 1,434 | 590 |
| LINK / WETH | Ethereum | IN RANGE | 6.851 | 6.737 - 7.216 | 6.582 - 7.12 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,381 | 1,375 - 1,475 | 1,323 - 1,440 | 591 |
| USDC / USDT | Ethereum | IN RANGE | 0.997 | 0.9731 - 1.021 | 0.9703 - 1.024 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,381 | 1,374 - 1,475 | 1,323 - 1,440 | 592 |
| WBTC / WETH | Ethereum | IN RANGE | 4.564e+04 | 4.507e+04 - 4.783e+04 | 4.409e+04 - 4.718e+04 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.564e+04 | 4.458e+04 - 4.817e+04 | 4.367e+04 - 4.761e+04 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.54e+04 | 4.521e+04 - 4.781e+04 | 4.398e+04 - 4.681e+04 | 593 |
| AAVE / WETH | Ethereum | RE-RANGE | 86.37 | 82.89 - 91.43 | 81.98 - 90.75 | 594 |
| UNI / WETH | Ethereum | RE-RANGE | 3.79 | 3.68 - 4.026 | 3.607 - 3.973 | 595 |
| WETH / USDC | Ethereum | RE-RANGE | 1,382 | 1,371 - 1,477 | 1,321 - 1,443 | 596 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.554e+04 | 4.5e+04 - 4.774e+04 | 4.399e+04 - 4.708e+04 | 597 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.554e+04 | 4.503e+04 - 4.779e+04 | 4.398e+04 - 4.709e+04 | 598 |
| NVDAc / WETH | Base | RE-RANGE | 123.5 | 119.3 - 129.2 | 118.4 - 128.6 | 599 |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 123.7 | 117.8 - 129.6 | 117.9 - 129.5 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 122.8 | 112.6 - 133 | 112.6 - 133 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 630.6 | 697.9 - 778.2 | 590.5 - 670.8 | - |

## Why each action fired

- **WETH / USDC** - price within 20% of width of lower edge (0.74%)
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / DAI** - price below lower edge (1,381 vs 1,382-1,468)
- **WETH / USDT** - price within 20% of width of lower edge (0.48%)
- **WETH / USDC** - price within 20% of width of lower edge (0.55%); outlook flipped bearish
- **cbBTC / WETH** - price within 20% of width of lower edge (0.42%); outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (0.79%); outlook flipped bearish
- **WBTC / USDC** - price within 20% of width of lower edge (1.18%); outlook flipped bearish
- **cbZEC / WETH** - price below lower edge (630.6 vs 697.9-778.2); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
