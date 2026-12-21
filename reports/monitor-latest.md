# StarPool monitor run

- Run at: 2026-12-21T09:08:34+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 13
- IN RANGE (silent): 6
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 0
- Pools that failed: 1
  - cbZEC / USDC: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,491 | 1,453 - 1,588 | 1,428 - 1,555 | - |
| LINK / WETH | Ethereum | IN RANGE | 7.779 | 7.571 - 8.153 | 7.508 - 8.05 | - |
| cbBTC / WETH | Base | IN RANGE | 4.552e+04 | 4.369e+04 - 4.792e+04 | 4.373e+04 - 4.732e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.528e+04 | 4.372e+04 - 4.824e+04 | 4.324e+04 - 4.732e+04 | 1491 |
| WETH / DAI | Ethereum | RE-RANGE | 1,492 | 1,465 - 1,571 | 1,442 - 1,541 | 1492 |
| WETH / USDC | Ethereum | RE-RANGE | 1,497 | 1,443 - 1,571 | 1,435 - 1,559 | 1493 |
| AAVE / WETH | Ethereum | IN RANGE | 93.43 | 90.91 - 99.23 | 89.73 - 97.13 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.538e+04 | 4.44e+04 - 4.751e+04 | 4.402e+04 - 4.675e+04 | - |
| UNI / WETH | Ethereum | RE-RANGE | 4.396 | 4.266 - 4.673 | 4.194 - 4.597 | 1494 |
| USDC / USDT | Ethereum | IN RANGE | 0.9968 | 0.9731 - 1.021 | 0.9623 - 1.031 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,492 | 1,455 - 1,583 | 1,432 - 1,552 | 1495 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.536e+04 | 4.437e+04 - 4.763e+04 | 4.387e+04 - 4.685e+04 | 1496 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.551e+04 | 4.416e+04 - 4.767e+04 | 4.39e+04 - 4.711e+04 | 1497 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.53e+04 | 4.394e+04 - 4.809e+04 | 4.339e+04 - 4.722e+04 | 1498 |
| WETH / USDC | Ethereum | RE-RANGE | 1,491 | 1,451 - 1,589 | 1,427 - 1,556 | 1499 |
| RLB / USDC | Ethereum | RE-RANGE | 0.07584 | 0.07042 - 0.0806 | 0.07087 - 0.08081 | 1500 |
| cbZEC / USDC | Base | RE-RANGE | 644 | 587.4 - 710.6 | 585 - 703 | - |
| ANTc / USDC | Base | RE-RANGE | 152.3 | 135.8 - 160.3 | 139.3 - 165.3 | 1501 |
| NVDAc / USDC | Base | RE-RANGE | 144.5 | 133.5 - 145.9 | 138.8 - 150.2 | 1502 |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **RLB / USDC** - outlook flipped bearish
- **cbZEC / USDC** - outlook flipped bearish
- **NVDAc / USDC** - price within 20% of width of upper edge (0.94%); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
