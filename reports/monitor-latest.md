# StarPool monitor run

- Run at: 2026-12-25T18:57:44+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 17
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: WBTC / WETH, WBTC / USDT, NVDAc / WETH, cbZEC / WETH, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,576 | 1,514 - 1,635 | 1,513 - 1,638 | 2121 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.941e+04 | 4.743e+04 - 5.122e+04 | 4.747e+04 - 5.136e+04 | 2122 |
| cbBTC / WETH | Base | RE-RANGE | 4.943e+04 | 4.674e+04 - 5.192e+04 | 4.675e+04 - 5.211e+04 | 2123 |
| cbBTC / WETH | Base | IN RANGE | 4.95e+04 | 4.733e+04 - 5.158e+04 | 4.727e+04 - 5.174e+04 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,575 | 1,515 - 1,633 | 1,514 - 1,636 | 2124 |
| WETH / USDC | Ethereum | RE-RANGE | 1,575 | 1,510 - 1,639 | 1,509 - 1,641 | 2125 |
| WETH / USDC | Ethereum | RE-RANGE | 1,576 | 1,513 - 1,635 | 1,512 - 1,639 | 2126 |
| cbBTC / USDC | Base | RE-RANGE | 4.945e+04 | 4.685e+04 - 5.182e+04 | 4.688e+04 - 5.203e+04 | 2127 |
| USDC / USDT | Ethereum | IN RANGE | 1.005 | 0.9743 - 1.021 | 0.976 - 1.033 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,575 | 1,509 - 1,641 | 1,509 - 1,642 | 2128 |
| wstETH / WETH | Ethereum | RE-RANGE | 1,973 | 1,875 - 2,068 | 1,876 - 2,070 | 2129 |
| WETH / DAI | Ethereum | RE-RANGE | 1,575 | 1,515 - 1,637 | 1,513 - 1,638 | 2130 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.946e+04 | 4.743e+04 - 5.127e+04 | 4.752e+04 - 5.141e+04 | 2131 |
| AAVE / WETH | Ethereum | RE-RANGE | 94.47 | 89.21 - 99.06 | 89.63 - 99.31 | 2132 |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.902e+04 | 4.739e+04 - 5.057e+04 | 4.729e+04 - 5.075e+04 | - |
| WBTC / USDT | Ethereum | RE-RANGE (deferred) | 4.947e+04 | 4.762e+04 - 5.11e+04 | 4.766e+04 - 5.127e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 139.6 | 134.7 - 144.7 | 134.2 - 145 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 806.4 | 739.8 - 872.9 | 739.8 - 872.9 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 810.5 | 717 - 862.8 | 736.9 - 884.1 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **wstETH / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
