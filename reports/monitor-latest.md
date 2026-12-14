# StarPool monitor run

- Run at: 2026-12-14T12:05:58+00:00
- Positions checked: 18
- NEW POSITION: 0
- RE-RANGE: 12
- IN RANGE (silent): 6
- Suppressed by 2h dedupe: 0
- Alerts sent: 11
- Alerts deferred by cap (12): 0
- Pools that failed: 1
  - ANTc / USDC: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| ADI / USDC | Ethereum | IN RANGE | 6.933 | 6.754 - 7.139 | 6.748 - 7.118 | - |
| LINK / WETH | Ethereum | IN RANGE | 7.208 | 6.98 - 7.472 | 6.995 - 7.422 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9979 | 0.9731 - 1.021 | 0.9736 - 1.022 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.694e+04 | 4.524e+04 - 4.928e+04 | 4.481e+04 - 4.906e+04 | 523 |
| UNI / WETH | Ethereum | IN RANGE | 3.999 | 3.83 - 4.154 | 3.823 - 4.174 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.693e+04 | 4.584e+04 - 4.99e+04 | 4.522e+04 - 4.864e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,455 | 1,447 - 1,522 | 1,412 - 1,497 | 524 |
| WBTC / WETH | Ethereum | IN RANGE | 4.695e+04 | 4.599e+04 - 4.859e+04 | 4.57e+04 - 4.82e+04 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,455 | 1,455 - 1,517 | 1,419 - 1,492 | 525 |
| WETH / USDC | Ethereum | RE-RANGE | 1,453 | 1,437 - 1,529 | 1,408 - 1,498 | 526 |
| WETH / USDT | Ethereum | RE-RANGE | 1,455 | 1,438 - 1,509 | 1,413 - 1,496 | 527 |
| cbBTC / WETH | Base | RE-RANGE | 4.692e+04 | 4.611e+04 - 4.841e+04 | 4.565e+04 - 4.819e+04 | 528 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.686e+04 | 4.603e+04 - 4.842e+04 | 4.56e+04 - 4.812e+04 | 529 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.694e+04 | 4.604e+04 - 4.841e+04 | 4.564e+04 - 4.824e+04 | 530 |
| WETH / USDC | Ethereum | RE-RANGE | 1,453 | 1,430 - 1,506 | 1,409 - 1,497 | 531 |
| AAVE / WETH | Ethereum | RE-RANGE | 89.83 | 87.25 - 95.46 | 85.62 - 94.03 | 532 |
| ANTc / USDC | Base | RE-RANGE | 118.9 | 111.2 - 126.1 | 111.4 - 126.5 | - |
| NVDAc / USDC | Base | RE-RANGE | 127.9 | 123.2 - 133.4 | 122.4 - 133.4 | 533 |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (0.52%); outlook flipped bearish
- **WETH / DAI** - price within 20% of width of lower edge (0.04%); outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (1.12%); outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **ANTc / USDC** - outlook flipped bearish
- **NVDAc / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
