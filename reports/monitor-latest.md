# StarPool monitor run

- Run at: 2026-12-22T07:11:43+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 13
- IN RANGE (silent): 7
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 1
  - deferred: NVDAc / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | IN RANGE | 1,451 | 1,423 - 1,546 | 1,380 - 1,523 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.479e+04 | 4.335e+04 - 4.79e+04 | 4.234e+04 - 4.724e+04 | 1625 |
| cbBTC / WETH | Base | IN RANGE | 4.476e+04 | 4.369e+04 - 4.792e+04 | 4.283e+04 - 4.669e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.478e+04 | 4.353e+04 - 4.767e+04 | 4.253e+04 - 4.702e+04 | 1626 |
| LINK / WETH | Ethereum | IN RANGE | 7.501 | 7.343 - 7.904 | 7.205 - 7.798 | - |
| USDC / USDT | Ethereum | IN RANGE | 1.001 | 0.9731 - 1.021 | 0.9695 - 1.032 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,449 | 1,413 - 1,540 | 1,374 - 1,523 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,454 | 1,429 - 1,557 | 1,383 - 1,525 | 1627 |
| WBTC / WETH | Ethereum | IN RANGE | 4.479e+04 | 4.355e+04 - 4.637e+04 | 4.313e+04 - 4.644e+04 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,450 | 1,430 - 1,531 | 1,390 - 1,510 | 1628 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.474e+04 | 4.359e+04 - 4.761e+04 | 4.256e+04 - 4.692e+04 | 1629 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.31 | 89.47 - 96.48 | 87.54 - 95.08 | 1630 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.477e+04 | 4.399e+04 - 4.731e+04 | 4.29e+04 - 4.663e+04 | 1631 |
| WETH / USDC | Ethereum | RE-RANGE | 1,450 | 1,428 - 1,557 | 1,379 - 1,521 | 1632 |
| WETH / USDT | Ethereum | RE-RANGE | 1,450 | 1,440 - 1,565 | 1,381 - 1,519 | 1633 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.477e+04 | 4.403e+04 - 4.718e+04 | 4.301e+04 - 4.653e+04 | 1634 |
| NVDAc / USDC | Base | RE-RANGE | 135.8 | 131.9 - 145.3 | 128.9 - 142.7 | 1635 |
| ANTc / USDC | Base | RE-RANGE | 147.2 | 129.6 - 158.9 | 132.3 - 162 | 1636 |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 135.6 | 136.2 - 147.9 | 128.9 - 142.2 | - |
| cbZEC / USDC | Base | IN RANGE | 598.3 | 561 - 662.7 | 545.9 - 650.7 | - |

## Why each action fired

- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (1.71%); outlook flipped bearish
- **WETH / DAI** - price within 20% of width of lower edge (1.39%); outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (1.49%); outlook flipped bearish
- **WETH / USDT** - price within 20% of width of lower edge (0.70%); outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **NVDAc / USDC** - outlook flipped bearish
- **ANTc / USDC** - outlook flipped bearish
- **NVDAc / WETH** - price below lower edge (135.6 vs 136.2-147.9); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
