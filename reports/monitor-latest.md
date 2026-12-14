# StarPool monitor run

- Run at: 2026-12-14T21:26:29+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 16
- IN RANGE (silent): 4
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 4
  - deferred: WBTC / USDT, NVDAc / WETH, NVDAc / USDC, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | RE-RANGE | 1,425 | 1,408 - 1,498 | 1,371 - 1,478 | 576 |
| ADI / USDC | Ethereum | IN RANGE | 6.956 | 6.769 - 7.135 | 6.766 - 7.146 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.65e+04 | 4.45e+04 - 4.895e+04 | 4.423e+04 - 4.877e+04 | 577 |
| WETH / USDT | Ethereum | RE-RANGE | 1,425 | 1,417 - 1,503 | 1,375 - 1,475 | 578 |
| LINK / WETH | Ethereum | RE-RANGE | 6.977 | 6.98 - 7.472 | 6.737 - 7.216 | 579 |
| USDC / USDT | Ethereum | IN RANGE | 0.9988 | 0.9731 - 1.021 | 0.972 - 1.026 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,424 | 1,398 - 1,493 | 1,374 - 1,475 | 580 |
| WBTC / WETH | Ethereum | IN RANGE | 4.624e+04 | 4.507e+04 - 4.783e+04 | 4.482e+04 - 4.767e+04 | - |
| WBTC / WETH | Ethereum | RE-RANGE | 4.638e+04 | 4.584e+04 - 4.99e+04 | 4.458e+04 - 4.817e+04 | 581 |
| cbBTC / WETH | Base | RE-RANGE | 4.651e+04 | 4.564e+04 - 4.823e+04 | 4.521e+04 - 4.781e+04 | 582 |
| WETH / DAI | Ethereum | RE-RANGE | 1,425 | 1,407 - 1,488 | 1,382 - 1,468 | 583 |
| UNI / WETH | Ethereum | RE-RANGE | 3.853 | 3.723 - 4.072 | 3.68 - 4.026 | 584 |
| WETH / USDC | Ethereum | RE-RANGE | 1,424 | 1,394 - 1,495 | 1,371 - 1,477 | 585 |
| AAVE / WETH | Ethereum | RE-RANGE | 87.16 | 83.46 - 91.99 | 82.89 - 91.43 | 586 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.637e+04 | 4.539e+04 - 4.812e+04 | 4.5e+04 - 4.774e+04 | 587 |
| WBTC / USDT | Ethereum | RE-RANGE (deferred) | 4.641e+04 | 4.527e+04 - 4.801e+04 | 4.503e+04 - 4.779e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 124.2 | 120.1 - 129.6 | 119.3 - 129.2 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 123.7 | 120.5 - 131.9 | 117.8 - 129.6 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 122.8 | 121.3 - 139.4 | 112.6 - 133 | - |
| cbZEC / USDC | Base | IN RANGE | 663 | 642.3 - 727.2 | 615.5 - 710.4 | - |

## Why each action fired

- **WETH / USDC** - price within 20% of width of lower edge (1.15%)
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDT** - price within 20% of width of lower edge (0.58%)
- **LINK / WETH** - price below lower edge (6.977 vs 6.98-7.472)
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of lower edge (1.15%)
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **NVDAc / USDC** - outlook flipped bearish
- **ANTc / USDC** - price within 20% of width of lower edge (1.23%); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
