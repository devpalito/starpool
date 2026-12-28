# StarPool monitor run

- Run at: 2026-12-28T19:03:48+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 16
- IN RANGE (silent): 4
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 4
  - deferred: SHFL / USDC, NVDAc / WETH, NVDAc / USDC, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | RE-RANGE | 1,539 | 1,519 - 1,647 | 1,497 - 1,581 | 2321 |
| WETH / USDT | Ethereum | RE-RANGE | 1,540 | 1,514 - 1,599 | 1,497 - 1,582 | 2322 |
| USDC / USDT | Ethereum | IN RANGE | 0.994 | 0.9735 - 1.021 | 0.9706 - 1.018 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.847e+04 | 4.658e+04 - 5.03e+04 | 4.663e+04 - 5.032e+04 | 2323 |
| cbBTC / WETH | Base | IN RANGE | 4.842e+04 | 4.733e+04 - 5.158e+04 | 4.702e+04 - 4.983e+04 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.846e+04 | 4.625e+04 - 5.052e+04 | 4.628e+04 - 5.064e+04 | 2324 |
| WBTC / WETH | Ethereum | IN RANGE | 4.839e+04 | 4.697e+04 - 5.083e+04 | 4.711e+04 - 4.966e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,539 | 1,515 - 1,599 | 1,494 - 1,584 | 2325 |
| WETH / DAI | Ethereum | RE-RANGE | 1,541 | 1,516 - 1,588 | 1,506 - 1,576 | 2326 |
| WETH / USDT | Ethereum | RE-RANGE | 1,539 | 1,529 - 1,609 | 1,497 - 1,581 | 2327 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.846e+04 | 4.654e+04 - 5.02e+04 | 4.674e+04 - 5.017e+04 | 2328 |
| AAVE / WETH | Ethereum | RE-RANGE | 92.21 | 90.29 - 96.84 | 88.63 - 95.79 | 2329 |
| WETH / USDC | Ethereum | RE-RANGE | 1,539 | 1,514 - 1,598 | 1,495 - 1,583 | 2330 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.86e+04 | 4.761e+04 - 5.137e+04 | 4.727e+04 - 4.993e+04 | 2331 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.84e+04 | 4.725e+04 - 5.159e+04 | 4.701e+04 - 4.98e+04 | 2332 |
| SHFL / USDC | Ethereum | RE-RANGE (deferred) | 0.2968 | 0.2482 - 0.3191 | 0.2597 - 0.3339 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 140.8 | 135.4 - 143.1 | 136.4 - 145.2 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 141.2 | 135.5 - 149.2 | 134 - 148.4 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 153.4 | 144.1 - 168.8 | 142.7 - 164.2 | - |
| cbZEC / USDC | Base | IN RANGE | 799.8 | 735.6 - 882.1 | 759.7 - 840 | - |

## Why each action fired

- **WETH / USDC** - price within 20% of width of lower edge (1.28%)
- **WETH / USDT** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDT** - price within 20% of width of lower edge (0.68%); outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **NVDAc / USDC** - outlook flipped bearish
- **ANTc / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
