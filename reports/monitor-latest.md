# StarPool monitor run

- Run at: 2026-12-22T22:51:04+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 19
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 7
  - deferred: WETH / USDT, WBTC / WETH, WBTC / WETH, NVDAc / WETH, ANTc / USDC, NVDAc / USDC, cbZEC / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / WETH | Base | RE-RANGE | 4.833e+04 | 4.437e+04 - 4.908e+04 | 4.557e+04 - 5.109e+04 | 1711 |
| cbBTC / USDC | Base | RE-RANGE | 4.837e+04 | 4.441e+04 - 4.88e+04 | 4.579e+04 - 5.094e+04 | 1712 |
| WETH / USDT | Ethereum | RE-RANGE | 1,552 | 1,443 - 1,588 | 1,470 - 1,634 | 1713 |
| LINK / WETH | Ethereum | RE-RANGE | 8.048 | 7.343 - 7.904 | 7.691 - 8.405 | 1714 |
| WETH / USDC | Ethereum | RE-RANGE | 1,552 | 1,413 - 1,540 | 1,465 - 1,638 | 1715 |
| USDC / USDT | Ethereum | IN RANGE | 0.996 | 0.9731 - 1.021 | 0.9677 - 1.024 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,553 | 1,442 - 1,586 | 1,471 - 1,634 | 1716 |
| WETH / DAI | Ethereum | RE-RANGE | 1,550 | 1,451 - 1,578 | 1,478 - 1,622 | 1717 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.842e+04 | 4.494e+04 - 4.867e+04 | 4.62e+04 - 5.065e+04 | 1718 |
| cbBTC / WETH | Base | RE-RANGE | 4.815e+04 | 4.457e+04 - 4.858e+04 | 4.574e+04 - 5.055e+04 | 1719 |
| AAVE / WETH | Ethereum | RE-RANGE | 94.17 | 87.56 - 95.33 | 89.64 - 98.7 | 1720 |
| WETH / USDC | Ethereum | RE-RANGE | 1,552 | 1,440 - 1,582 | 1,471 - 1,632 | 1721 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.826e+04 | 4.476e+04 - 4.865e+04 | 4.591e+04 - 5.061e+04 | 1722 |
| WETH / USDT | Ethereum | RE-RANGE (deferred) | 1,550 | 1,443 - 1,584 | 1,471 - 1,630 | - |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.835e+04 | 4.44e+04 - 4.878e+04 | 4.575e+04 - 5.095e+04 | - |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.897e+04 | 4.48e+04 - 4.839e+04 | 4.678e+04 - 5.115e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 135.8 | 128.3 - 141.6 | 129.1 - 142.6 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 139.4 | 122.2 - 153.9 | 124.1 - 154.6 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 135.2 | 126.7 - 142.5 | 127.1 - 143.4 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 803.9 | 632.2 - 723.8 | 727.8 - 880.1 | - |

## Why each action fired

- **cbBTC / WETH** - price within 20% of width of upper edge (1.56%); outlook flipped bearish
- **cbBTC / USDC** - price within 20% of width of upper edge (0.91%); outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **LINK / WETH** - price above upper edge (8.048 vs 7.343-7.904)
- **WETH / USDC** - price above upper edge (1,552 vs 1,413-1,540)
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / USDT** - price within 20% of width of upper edge (0.50%); outlook flipped bearish
- **cbBTC / WETH** - price within 20% of width of upper edge (0.91%); outlook flipped bearish
- **AAVE / WETH** - price within 20% of width of upper edge (1.23%); outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - price within 20% of width of upper edge (0.80%); outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of upper edge (0.89%); outlook flipped bearish
- **WBTC / WETH** - price above upper edge (4.897e+04 vs 4.48e+04-4.839e+04); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
