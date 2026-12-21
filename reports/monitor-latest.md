# StarPool monitor run

- Run at: 2026-12-21T16:59:23+00:00
- Positions checked: 20
- NEW POSITION: 2
- RE-RANGE: 14
- IN RANGE (silent): 4
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 4
  - deferred: NVDAc / WETH, NVDAc / USDC, cbZEC / USDC, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | NEW POSITION | 1,485 | - | 1,423 - 1,546 | 1541 |
| cbBTC / WETH | Base | NEW POSITION | 4.528e+04 | - | 4.302e+04 - 4.755e+04 | 1542 |
| cbBTC / USDC | Base | RE-RANGE | 4.532e+04 | 4.285e+04 - 4.703e+04 | 4.329e+04 - 4.735e+04 | 1543 |
| WETH / USDC | Ethereum | IN RANGE | 1,487 | 1,413 - 1,540 | 1,424 - 1,549 | - |
| cbBTC / WETH | Base | IN RANGE | 4.518e+04 | 4.369e+04 - 4.792e+04 | 4.344e+04 - 4.693e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9988 | 0.9731 - 1.021 | 0.9671 - 1.03 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,484 | 1,424 - 1,530 | 1,434 - 1,535 | 1544 |
| WETH / USDC | Ethereum | RE-RANGE | 1,485 | 1,409 - 1,535 | 1,423 - 1,546 | 1545 |
| WBTC / WETH | Ethereum | IN RANGE | 4.516e+04 | 4.355e+04 - 4.637e+04 | 4.373e+04 - 4.659e+04 | - |
| UNI / WETH | Ethereum | RE-RANGE | 4.28 | 4.083 - 4.509 | 4.077 - 4.482 | 1546 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.535e+04 | 4.301e+04 - 4.691e+04 | 4.347e+04 - 4.722e+04 | 1547 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.522e+04 | 4.336e+04 - 4.662e+04 | 4.365e+04 - 4.679e+04 | 1548 |
| WETH / USDT | Ethereum | RE-RANGE | 1,485 | 1,414 - 1,535 | 1,425 - 1,544 | 1549 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.69 | 88.67 - 95.78 | 88.11 - 95.27 | 1550 |
| WETH / USDC | Ethereum | RE-RANGE | 1,487 | 1,410 - 1,539 | 1,424 - 1,549 | 1551 |
| RLB / USDC | Ethereum | RE-RANGE | 0.07798 | 0.0715 - 0.08167 | 0.07232 - 0.08364 | 1552 |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 142.3 | 136.2 - 146.8 | 136.8 - 147.8 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 141 | 134 - 147.2 | 134.6 - 147.3 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 616.3 | 584.9 - 694.2 | 564.3 - 668.3 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 141.9 | 124.9 - 154.1 | 127.7 - 156.1 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **RLB / USDC** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **cbZEC / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
