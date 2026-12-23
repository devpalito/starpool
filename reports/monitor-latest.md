# StarPool monitor run

- Run at: 2026-12-23T17:00:45+00:00
- Positions checked: 17
- NEW POSITION: 0
- RE-RANGE: 15
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 3
  - deferred: LINK / WETH, AAVE / WETH, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,506 | 1,421 - 1,566 | 1,438 - 1,574 | 1821 |
| cbBTC / WETH | Base | RE-RANGE | 4.685e+04 | 4.387e+04 - 4.916e+04 | 4.435e+04 - 4.936e+04 | 1822 |
| cbBTC / USDC | Base | RE-RANGE | 4.687e+04 | 4.405e+04 - 4.895e+04 | 4.454e+04 - 4.92e+04 | 1823 |
| USDC / USDT | Ethereum | IN RANGE | 1.004 | 0.9731 - 1.021 | 0.9784 - 1.03 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.679e+04 | 4.447e+04 - 4.866e+04 | 4.484e+04 - 4.873e+04 | 1824 |
| WETH / USDT | Ethereum | RE-RANGE | 1,506 | 1,422 - 1,566 | 1,439 - 1,573 | 1825 |
| WETH / USDC | Ethereum | RE-RANGE | 1,507 | 1,418 - 1,572 | 1,435 - 1,579 | 1826 |
| WETH / DAI | Ethereum | RE-RANGE | 1,505 | 1,430 - 1,559 | 1,444 - 1,566 | 1827 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.686e+04 | 4.399e+04 - 4.89e+04 | 4.455e+04 - 4.917e+04 | 1828 |
| WETH / USDC | Ethereum | RE-RANGE | 1,505 | 1,418 - 1,569 | 1,435 - 1,576 | 1829 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.679e+04 | 4.423e+04 - 4.89e+04 | 4.461e+04 - 4.896e+04 | 1830 |
| WBTC / WETH | Ethereum | IN RANGE | 4.68e+04 | 4.514e+04 - 4.939e+04 | 4.455e+04 - 4.905e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,505 | 1,418 - 1,569 | 1,433 - 1,578 | 1831 |
| cbBTC / WETH | Base | RE-RANGE | 4.691e+04 | 4.416e+04 - 4.869e+04 | 4.47e+04 - 4.913e+04 | 1832 |
| LINK / WETH | Ethereum | RE-RANGE (deferred) | 7.646 | 7.217 - 7.913 | 7.312 - 7.98 | - |
| AAVE / WETH | Ethereum | RE-RANGE (deferred) | 90.35 | 84.54 - 93.76 | 85.64 - 95.06 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 689.1 | 612.4 - 787.4 | 602.9 - 775.2 | - |

## Why each action fired

- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
