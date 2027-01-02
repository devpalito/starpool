# StarPool monitor run

- Run at: 2027-01-02T06:03:45+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 19
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 7
  - deferred: AAVE / WETH, WBTC / WETH, FLUID / WETH, NVDAc / WETH, cbZEC / USDC, cbZEC / WETH, NVDAc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | RE-RANGE | 1,527 | 1,535 - 1,656 | 1,462 - 1,592 | 2499 |
| cbBTC / USDC | Base | RE-RANGE | 4.696e+04 | 4.671e+04 - 5.158e+04 | 4.449e+04 - 4.944e+04 | 2500 |
| cbBTC / WETH | Base | RE-RANGE | 4.704e+04 | 4.742e+04 - 5.126e+04 | 4.505e+04 - 4.902e+04 | 2501 |
| USDC / USDT | Ethereum | IN RANGE | 0.9989 | 0.9735 - 1.021 | 0.9729 - 1.025 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,526 | 1,553 - 1,678 | 1,458 - 1,593 | 2502 |
| LINK / WETH | Ethereum | RE-RANGE | 7.102 | 7.109 - 7.795 | 6.703 - 7.501 | 2503 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.726e+04 | 4.724e+04 - 5.116e+04 | 4.554e+04 - 4.898e+04 | 2504 |
| WETH / DAI | Ethereum | RE-RANGE | 1,525 | 1,565 - 1,671 | 1,470 - 1,580 | 2505 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.691e+04 | 4.743e+04 - 5.093e+04 | 4.524e+04 - 4.859e+04 | 2506 |
| WETH / USDT | Ethereum | RE-RANGE | 1,525 | 1,559 - 1,678 | 1,463 - 1,587 | 2507 |
| WETH / USDC | Ethereum | RE-RANGE | 1,527 | 1,552 - 1,674 | 1,462 - 1,592 | 2508 |
| UNI / WETH | Ethereum | RE-RANGE | 4.506 | 4.622 - 5.164 | 4.272 - 4.741 | 2509 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.691e+04 | 4.709e+04 - 5.118e+04 | 4.507e+04 - 4.876e+04 | 2510 |
| AAVE / WETH | Ethereum | RE-RANGE (deferred) | 90.76 | 92.18 - 103.5 | 86.2 - 95.32 | - |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.699e+04 | 4.726e+04 - 5.159e+04 | 4.49e+04 - 4.908e+04 | - |
| FLUID / WETH | Ethereum | RE-RANGE (deferred) | 1.246 | 1.343 - 1.727 | 1.09 - 1.402 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 132.1 | 130.6 - 140.3 | 127.7 - 136.5 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 898.2 | 967.2 - 1,113 | 816.6 - 979.9 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 900.1 | 958.2 - 1,121 | 811.1 - 989.2 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 131.4 | 130.6 - 141.2 | 126.3 - 136.5 | - |

## Why each action fired

- **WETH / USDC** - price below lower edge (1,527 vs 1,535-1,656)
- **cbBTC / USDC** - price within 20% of width of lower edge (0.54%); outlook flipped bearish
- **cbBTC / WETH** - price below lower edge (4.704e+04 vs 4.742e+04-5.126e+04)
- **WETH / USDC** - price below lower edge (1,526 vs 1,553-1,678); outlook flipped bearish
- **LINK / WETH** - price below lower edge (7.102 vs 7.109-7.795)
- **WBTC / WETH** - price within 20% of width of lower edge (0.04%)
- **WETH / DAI** - price below lower edge (1,525 vs 1,565-1,671); outlook flipped bearish
- **WBTC / USDT** - price below lower edge (4.691e+04 vs 4.743e+04-5.093e+04); outlook flipped bearish
- **WETH / USDT** - price below lower edge (1,525 vs 1,559-1,678); outlook flipped bearish
- **WETH / USDC** - price below lower edge (1,527 vs 1,552-1,674); outlook flipped bearish
- **UNI / WETH** - price below lower edge (4.506 vs 4.622-5.164); outlook flipped bearish
- **AAVE / WETH** - price below lower edge (90.76 vs 92.18-103.5); outlook flipped bearish
- **WBTC / WETH** - price below lower edge (4.699e+04 vs 4.726e+04-5.159e+04); outlook flipped bearish
- **FLUID / WETH** - price below lower edge (1.246 vs 1.343-1.727); outlook flipped bearish
- **cbZEC / USDC** - price below lower edge (898.2 vs 967.2-1,113); outlook flipped bearish
- **cbZEC / WETH** - price below lower edge (900.1 vs 958.2-1,121); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
