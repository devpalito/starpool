# StarPool monitor run

- Run at: 2026-12-15T03:52:20+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 15
- IN RANGE (silent): 5
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 3
  - deferred: NVDAc / USDC, cbZEC / WETH, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| LINK / WETH | Ethereum | IN RANGE | 6.859 | 6.737 - 7.216 | 6.625 - 7.094 | - |
| WETH / DAI | Ethereum | IN RANGE | 1,384 | 1,342 - 1,440 | 1,334 - 1,435 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.522e+04 | 4.32e+04 - 4.793e+04 | 4.281e+04 - 4.763e+04 | 612 |
| ADI / USDC | Ethereum | IN RANGE | 6.907 | 6.769 - 7.135 | 6.702 - 7.112 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,381 | 1,336 - 1,446 | 1,324 - 1,437 | 613 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.515e+04 | 4.414e+04 - 4.696e+04 | 4.367e+04 - 4.662e+04 | 614 |
| WBTC / WETH | Ethereum | IN RANGE | 4.544e+04 | 4.398e+04 - 4.701e+04 | 4.392e+04 - 4.696e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9961 | 0.9731 - 1.021 | 0.9692 - 1.023 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.535e+04 | 4.411e+04 - 4.7e+04 | 4.39e+04 - 4.679e+04 | 615 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.517e+04 | 4.411e+04 - 4.698e+04 | 4.367e+04 - 4.667e+04 | 616 |
| AAVE / WETH | Ethereum | RE-RANGE | 85.05 | 81.21 - 89.55 | 80.81 - 89.28 | 617 |
| WETH / USDC | Ethereum | RE-RANGE | 1,380 | 1,330 - 1,450 | 1,320 - 1,441 | 618 |
| UNI / WETH | Ethereum | RE-RANGE | 3.771 | 3.588 - 3.952 | 3.585 - 3.957 | 619 |
| WETH / USDC | Ethereum | RE-RANGE | 1,381 | 1,331 - 1,450 | 1,321 - 1,440 | 620 |
| WETH / USDT | Ethereum | RE-RANGE | 1,381 | 1,335 - 1,447 | 1,323 - 1,438 | 621 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.516e+04 | 4.458e+04 - 4.817e+04 | 4.317e+04 - 4.716e+04 | 622 |
| NVDAc / WETH | Base | RE-RANGE | 124.6 | 118.9 - 128.5 | 119.7 - 129.5 | 623 |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 124.6 | 118.5 - 129.9 | 118.7 - 130.4 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 634.6 | 596 - 673.3 | 596 - 673.3 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 126.5 | 113.2 - 133.8 | 116 - 136.9 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of lower edge (1.29%); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
