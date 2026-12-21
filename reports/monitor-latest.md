# StarPool monitor run

- Run at: 2026-12-21T15:04:38+00:00
- Positions checked: 20
- NEW POSITION: 2
- RE-RANGE: 15
- IN RANGE (silent): 3
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 2
  - deferred: NVDAc / USDC, ANTc / USDC
- Pools that failed: 3
  - cbBTC / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))
  - WETH / USDT: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))
  - AAVE / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / WETH | Base | NEW POSITION | 4.487e+04 | - | 4.253e+04 - 4.721e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.494e+04 | 4.308e+04 - 4.71e+04 | 4.285e+04 - 4.703e+04 | 1529 |
| cbBTC / WETH | Base | IN RANGE | 4.513e+04 | 4.369e+04 - 4.792e+04 | 4.333e+04 - 4.693e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,476 | 1,453 - 1,588 | 1,413 - 1,540 | 1530 |
| WETH / USDT | Ethereum | NEW POSITION | 1,475 | - | 1,413 - 1,537 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,472 | 1,429 - 1,549 | 1,409 - 1,535 | 1531 |
| WETH / DAI | Ethereum | RE-RANGE | 1,477 | 1,439 - 1,539 | 1,424 - 1,530 | 1532 |
| USDC / USDT | Ethereum | IN RANGE | 0.9979 | 0.9731 - 1.021 | 0.9655 - 1.03 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.493e+04 | 4.355e+04 - 4.637e+04 | 4.352e+04 - 4.634e+04 | - |
| UNI / WETH | Ethereum | RE-RANGE | 4.296 | 4.138 - 4.543 | 4.083 - 4.509 | 1533 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.499e+04 | 4.352e+04 - 4.666e+04 | 4.336e+04 - 4.662e+04 | 1534 |
| WETH / USDT | Ethereum | RE-RANGE | 1,475 | 1,430 - 1,547 | 1,414 - 1,535 | 1535 |
| AAVE / WETH | Ethereum | RE-RANGE | 92.23 | 89.07 - 96.1 | 88.67 - 95.78 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.505e+04 | 4.358e+04 - 4.645e+04 | 4.355e+04 - 4.654e+04 | 1536 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.496e+04 | 4.323e+04 - 4.7e+04 | 4.301e+04 - 4.691e+04 | 1537 |
| WETH / USDC | Ethereum | RE-RANGE | 1,474 | 1,425 - 1,549 | 1,410 - 1,539 | 1538 |
| NVDAc / WETH | Base | RE-RANGE | 141.5 | 139.3 - 148.9 | 136.2 - 146.8 | 1539 |
| cbZEC / USDC | Base | RE-RANGE | 639.6 | 587.8 - 700.2 | 584.9 - 694.2 | 1540 |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 140.6 | 138 - 150.6 | 134 - 147.2 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 139.5 | 136.4 - 162.1 | 124.9 - 154.1 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (1.59%)
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
