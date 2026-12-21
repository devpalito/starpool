# StarPool monitor run

- Run at: 2026-12-21T13:08:42+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 16
- IN RANGE (silent): 4
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 4
  - deferred: NVDAc / WETH, cbZEC / USDC, ANTc / USDC, NVDAc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,487 | 1,453 - 1,588 | 1,426 - 1,548 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.509e+04 | 4.311e+04 - 4.722e+04 | 4.308e+04 - 4.71e+04 | 1515 |
| LINK / WETH | Ethereum | IN RANGE | 7.7 | 7.571 - 8.153 | 7.417 - 7.983 | - |
| cbBTC / WETH | Base | IN RANGE | 4.508e+04 | 4.369e+04 - 4.792e+04 | 4.327e+04 - 4.688e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,489 | 1,431 - 1,555 | 1,429 - 1,549 | 1516 |
| WETH / DAI | Ethereum | RE-RANGE | 1,489 | 1,441 - 1,543 | 1,439 - 1,539 | 1517 |
| USDC / USDT | Ethereum | IN RANGE | 1 | 0.9731 - 1.021 | 0.9678 - 1.033 | - |
| WBTC / WETH | Ethereum | RE-RANGE | 4.496e+04 | 4.44e+04 - 4.751e+04 | 4.355e+04 - 4.637e+04 | 1518 |
| UNI / WETH | Ethereum | RE-RANGE | 4.34 | 4.208 - 4.607 | 4.138 - 4.543 | 1519 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.509e+04 | 4.355e+04 - 4.672e+04 | 4.352e+04 - 4.666e+04 | 1520 |
| WETH / USDT | Ethereum | RE-RANGE | 1,489 | 1,432 - 1,552 | 1,430 - 1,547 | 1521 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.502e+04 | 4.366e+04 - 4.661e+04 | 4.358e+04 - 4.645e+04 | 1522 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.512e+04 | 4.322e+04 - 4.709e+04 | 4.323e+04 - 4.7e+04 | 1523 |
| AAVE / WETH | Ethereum | RE-RANGE | 92.58 | 89.72 - 97.06 | 89.07 - 96.1 | 1524 |
| WETH / USDC | Ethereum | RE-RANGE | 1,487 | 1,427 - 1,556 | 1,425 - 1,549 | 1525 |
| RLB / USDC | Ethereum | RE-RANGE | 0.07659 | 0.07115 - 0.08127 | 0.0715 - 0.08167 | 1526 |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 144.1 | 139.7 - 149.3 | 139.3 - 148.9 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 644 | 584.3 - 702.2 | 587.8 - 700.2 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 149.3 | 136.9 - 163.4 | 136.4 - 162.1 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 144.3 | 138.2 - 150 | 138 - 150.6 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of lower edge (1.25%)
- **UNI / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **RLB / USDC** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
