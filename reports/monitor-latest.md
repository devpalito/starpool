# StarPool monitor run

- Run at: 2026-12-23T19:00:22+00:00
- Positions checked: 17
- NEW POSITION: 0
- RE-RANGE: 15
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 3
  - deferred: cbBTC / WETH, AAVE / WETH, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,511 | 1,438 - 1,574 | 1,441 - 1,580 | 1833 |
| cbBTC / WETH | Base | RE-RANGE | 4.688e+04 | 4.435e+04 - 4.936e+04 | 4.433e+04 - 4.943e+04 | 1834 |
| cbBTC / USDC | Base | RE-RANGE | 4.688e+04 | 4.454e+04 - 4.92e+04 | 4.45e+04 - 4.925e+04 | 1835 |
| USDC / USDT | Ethereum | IN RANGE | 1.002 | 0.9731 - 1.021 | 0.9768 - 1.028 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.68e+04 | 4.484e+04 - 4.873e+04 | 4.484e+04 - 4.876e+04 | 1836 |
| WETH / USDT | Ethereum | RE-RANGE | 1,510 | 1,439 - 1,573 | 1,443 - 1,578 | 1837 |
| WETH / USDC | Ethereum | RE-RANGE | 1,511 | 1,435 - 1,579 | 1,438 - 1,584 | 1838 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.687e+04 | 4.455e+04 - 4.917e+04 | 4.454e+04 - 4.921e+04 | 1839 |
| WETH / USDC | Ethereum | RE-RANGE | 1,510 | 1,435 - 1,576 | 1,439 - 1,582 | 1840 |
| WETH / DAI | Ethereum | RE-RANGE | 1,510 | 1,444 - 1,566 | 1,445 - 1,575 | 1841 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.692e+04 | 4.461e+04 - 4.896e+04 | 4.47e+04 - 4.914e+04 | 1842 |
| WBTC / WETH | Ethereum | IN RANGE | 4.684e+04 | 4.514e+04 - 4.939e+04 | 4.457e+04 - 4.911e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,510 | 1,433 - 1,578 | 1,437 - 1,584 | 1843 |
| UNI / WETH | Ethereum | RE-RANGE | 4.403 | 3.992 - 4.468 | 4.155 - 4.651 | 1844 |
| cbBTC / WETH | Base | RE-RANGE (deferred) | 4.678e+04 | 4.47e+04 - 4.913e+04 | 4.452e+04 - 4.904e+04 | - |
| AAVE / WETH | Ethereum | RE-RANGE (deferred) | 91.84 | 85.64 - 95.06 | 86.76 - 96.92 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 708.5 | 602.9 - 775.2 | 619.9 - 797.1 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
