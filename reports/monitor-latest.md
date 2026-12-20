# StarPool monitor run

- Run at: 2026-12-20T18:57:58+00:00
- Positions checked: 18
- NEW POSITION: 0
- RE-RANGE: 11
- IN RANGE (silent): 7
- Suppressed by 2h dedupe: 0
- Alerts sent: 11
- Alerts deferred by cap (12): 0

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / DAI | Ethereum | IN RANGE | 1,545 | 1,488 - 1,613 | 1,481 - 1,608 | - |
| ADI / USDC | Ethereum | IN RANGE | 6.887 | 6.769 - 7.135 | 6.712 - 7.062 | - |
| LINK / WETH | Ethereum | IN RANGE | 7.987 | 7.571 - 8.153 | 7.659 - 8.315 | - |
| wstETH / WETH | Ethereum | IN RANGE | 1,940 | 1,846 - 2,037 | 1,850 - 2,031 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.688e+04 | 4.463e+04 - 4.883e+04 | 4.475e+04 - 4.902e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.687e+04 | 4.406e+04 - 4.906e+04 | 4.435e+04 - 4.939e+04 | 1411 |
| WETH / USDC | Ethereum | RE-RANGE | 1,548 | 1,473 - 1,613 | 1,476 - 1,619 | 1412 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.693e+04 | 4.322e+04 - 4.78e+04 | 4.48e+04 - 4.906e+04 | 1413 |
| AAVE / WETH | Ethereum | IN RANGE | 95.2 | 90.91 - 99.23 | 90.52 - 99.88 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9974 | 0.9731 - 1.021 | 0.9615 - 1.033 | - |
| UNI / WETH | Ethereum | RE-RANGE | 4.457 | 4.207 - 4.688 | 4.213 - 4.702 | 1414 |
| WETH / USDC | Ethereum | RE-RANGE | 1,551 | 1,471 - 1,615 | 1,478 - 1,625 | 1415 |
| WETH / USDT | Ethereum | RE-RANGE | 1,545 | 1,471 - 1,607 | 1,475 - 1,614 | 1416 |
| cbBTC / WETH | Base | RE-RANGE | 4.671e+04 | 4.453e+04 - 4.897e+04 | 4.466e+04 - 4.875e+04 | 1417 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.669e+04 | 4.482e+04 - 4.861e+04 | 4.478e+04 - 4.86e+04 | 1418 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.669e+04 | 4.499e+04 - 4.855e+04 | 4.49e+04 - 4.847e+04 | 1419 |
| NVDAc / WETH | Base | RE-RANGE | 139.6 | 134.2 - 144.9 | 134.2 - 145 | 1420 |
| ANTc / USDC | Base | RE-RANGE | 154.4 | 134.3 - 165 | 139 - 169.7 | 1421 |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - price within 20% of width of upper edge (1.86%)
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **ANTc / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
