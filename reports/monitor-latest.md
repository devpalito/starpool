# StarPool monitor run

- Run at: 2026-12-15T05:54:45+00:00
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
| LINK / WETH | Ethereum | IN RANGE | 6.837 | 6.737 - 7.216 | 6.614 - 7.06 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,372 | 1,321 - 1,440 | 1,313 - 1,432 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.435e+04 | 4.281e+04 - 4.763e+04 | 4.195e+04 - 4.675e+04 | 624 |
| ADI / USDC | Ethereum | IN RANGE | 6.911 | 6.769 - 7.135 | 6.718 - 7.104 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,373 | 1,324 - 1,437 | 1,317 - 1,429 | 625 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.437e+04 | 4.367e+04 - 4.662e+04 | 4.284e+04 - 4.59e+04 | 626 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.447e+04 | 4.398e+04 - 4.701e+04 | 4.281e+04 - 4.613e+04 | 627 |
| cbBTC / WETH | Base | RE-RANGE | 4.442e+04 | 4.39e+04 - 4.679e+04 | 4.284e+04 - 4.6e+04 | 628 |
| USDC / USDT | Ethereum | IN RANGE | 0.997 | 0.9731 - 1.021 | 0.9694 - 1.025 | - |
| AAVE / WETH | Ethereum | RE-RANGE | 85.07 | 80.81 - 89.28 | 81.29 - 88.86 | 629 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.435e+04 | 4.367e+04 - 4.667e+04 | 4.279e+04 - 4.59e+04 | 630 |
| UNI / WETH | Ethereum | RE-RANGE | 3.774 | 3.585 - 3.957 | 3.591 - 3.956 | 631 |
| WETH / DAI | Ethereum | RE-RANGE | 1,373 | 1,342 - 1,440 | 1,323 - 1,423 | 632 |
| WETH / USDC | Ethereum | RE-RANGE | 1,372 | 1,320 - 1,441 | 1,312 - 1,431 | 633 |
| WETH / USDT | Ethereum | RE-RANGE | 1,373 | 1,323 - 1,438 | 1,316 - 1,431 | 634 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.44e+04 | 4.317e+04 - 4.716e+04 | 4.23e+04 - 4.649e+04 | 635 |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 124.3 | 119.7 - 129.5 | 119.5 - 129.1 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 124.2 | 118.7 - 130.4 | 118.4 - 130.1 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 637.9 | 596 - 673.3 | 600.1 - 675.7 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 124 | 116 - 136.9 | 113.5 - 134.4 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of lower edge (1.11%)
- **cbBTC / WETH** - price within 20% of width of lower edge (1.17%); outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
