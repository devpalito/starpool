# StarPool monitor run

- Run at: 2026-12-29T21:18:40+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: WBTC / WETH, WBTC / USDT, NVDAc / WETH, cbZEC / WETH, cbZEC / USDC, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,537 | 1,497 - 1,598 | 1,485 - 1,589 | 2361 |
| WETH / USDC | Ethereum | RE-RANGE | 1,538 | 1,524 - 1,618 | 1,485 - 1,590 | 2362 |
| cbBTC / USDC | Base | RE-RANGE | 4.806e+04 | 4.637e+04 - 5.026e+04 | 4.611e+04 - 5e+04 | 2363 |
| USDC / USDT | Ethereum | IN RANGE | 0.9986 | 0.9735 - 1.021 | 0.9744 - 1.023 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.801e+04 | 4.733e+04 - 5.158e+04 | 4.664e+04 - 4.937e+04 | 2364 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.03 | 90.28 - 99.08 | 86.39 - 95.66 | 2365 |
| WETH / USDC | Ethereum | RE-RANGE | 1,537 | 1,496 - 1,601 | 1,482 - 1,592 | 2366 |
| WBTC / WETH | Ethereum | IN RANGE | 4.797e+04 | 4.697e+04 - 5.083e+04 | 4.662e+04 - 4.932e+04 | - |
| LINK / WETH | Ethereum | RE-RANGE | 7.36 | 7.219 - 7.81 | 7.061 - 7.66 | 2367 |
| WETH / USDC | Ethereum | RE-RANGE | 1,538 | 1,498 - 1,598 | 1,486 - 1,590 | 2368 |
| WETH / USDT | Ethereum | RE-RANGE | 1,537 | 1,497 - 1,596 | 1,486 - 1,589 | 2369 |
| cbBTC / WETH | Base | RE-RANGE | 4.798e+04 | 4.606e+04 - 5.061e+04 | 4.575e+04 - 5.021e+04 | 2370 |
| WETH / DAI | Ethereum | RE-RANGE | 1,537 | 1,499 - 1,593 | 1,490 - 1,585 | 2371 |
| UNI / WETH | Ethereum | RE-RANGE | 4.532 | 4.347 - 4.997 | 4.227 - 4.837 | 2372 |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.805e+04 | 4.674e+04 - 5.017e+04 | 4.628e+04 - 4.982e+04 | - |
| WBTC / USDT | Ethereum | RE-RANGE (deferred) | 4.804e+04 | 4.727e+04 - 4.993e+04 | 4.656e+04 - 4.952e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 140.2 | 136.2 - 146.3 | 134.9 - 145.4 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 860.3 | 735.2 - 870.7 | 814.9 - 905.7 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 860.1 | 735.6 - 882.1 | 813.5 - 906.7 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 149.3 | 143.3 - 163.4 | 137.7 - 160.9 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (0.89%)
- **cbBTC / USDC** - outlook flipped bearish
- **cbBTC / WETH** - price within 20% of width of lower edge (1.42%)
- **AAVE / WETH** - price within 20% of width of lower edge (0.83%); outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **cbZEC / WETH** - price within 20% of width of upper edge (1.21%); outlook flipped bearish
- **cbZEC / USDC** - price within 20% of width of upper edge (2.55%); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
