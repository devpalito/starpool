# StarPool monitor run

- Run at: 2026-12-21T22:51:49+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 15
- IN RANGE (silent): 5
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 3
  - deferred: NVDAc / USDC, ANTc / USDC, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | IN RANGE | 1,487 | 1,423 - 1,546 | 1,421 - 1,553 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.509e+04 | 4.231e+04 - 4.676e+04 | 4.284e+04 - 4.735e+04 | 1577 |
| cbBTC / WETH | Base | IN RANGE | 4.492e+04 | 4.369e+04 - 4.792e+04 | 4.313e+04 - 4.671e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.511e+04 | 4.261e+04 - 4.662e+04 | 4.306e+04 - 4.716e+04 | 1578 |
| LINK / WETH | Ethereum | RE-RANGE | 7.623 | 7.571 - 8.153 | 7.343 - 7.904 | 1579 |
| WETH / USDC | Ethereum | IN RANGE | 1,486 | 1,413 - 1,540 | 1,419 - 1,553 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9956 | 0.9731 - 1.021 | 0.9632 - 1.028 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,487 | 1,421 - 1,522 | 1,434 - 1,539 | 1580 |
| WETH / USDC | Ethereum | RE-RANGE | 1,487 | 1,401 - 1,528 | 1,422 - 1,551 | 1581 |
| WBTC / WETH | Ethereum | IN RANGE | 4.538e+04 | 4.355e+04 - 4.637e+04 | 4.388e+04 - 4.688e+04 | - |
| WBTC / WETH | Ethereum | RE-RANGE | 4.513e+04 | 4.273e+04 - 4.653e+04 | 4.318e+04 - 4.708e+04 | 1582 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.515e+04 | 4.296e+04 - 4.62e+04 | 4.347e+04 - 4.682e+04 | 1583 |
| WETH / USDC | Ethereum | RE-RANGE | 1,487 | 1,401 - 1,527 | 1,422 - 1,552 | 1584 |
| WETH / USDT | Ethereum | RE-RANGE | 1,489 | 1,403 - 1,526 | 1,426 - 1,552 | 1585 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.42 | 86.53 - 94.03 | 87.66 - 95.18 | 1586 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.502e+04 | 4.324e+04 - 4.625e+04 | 4.347e+04 - 4.657e+04 | 1587 |
| NVDAc / WETH | Base | RE-RANGE | 142.1 | 134.6 - 146.2 | 136.2 - 147.9 | 1588 |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 141 | 134.3 - 146.5 | 134.8 - 147.1 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 146.3 | 131.2 - 158.9 | 131.6 - 161 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 613.7 | 563.4 - 664 | 563.8 - 663.6 | - |

## Why each action fired

- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **LINK / WETH** - price within 20% of width of lower edge (0.68%)
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
