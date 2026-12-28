# StarPool monitor run

- Run at: 2026-12-28T06:13:21+00:00
- Positions checked: 18
- NEW POSITION: 0
- RE-RANGE: 10
- IN RANGE (silent): 8
- Suppressed by 2h dedupe: 0
- Alerts sent: 10
- Alerts deferred by cap (12): 0

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,557 | 1,519 - 1,647 | 1,516 - 1,597 | - |
| WETH / USDT | Ethereum | IN RANGE | 1,553 | 1,529 - 1,609 | 1,513 - 1,593 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,556 | 1,530 - 1,618 | 1,514 - 1,599 | 2311 |
| USDC / USDT | Ethereum | IN RANGE | 0.999 | 0.9735 - 1.021 | 0.9752 - 1.023 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,552 | 1,550 - 1,632 | 1,516 - 1,588 | 2312 |
| cbBTC / WETH | Base | IN RANGE | 4.829e+04 | 4.733e+04 - 5.158e+04 | 4.675e+04 - 4.983e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.844e+04 | 4.725e+04 - 5.108e+04 | 4.658e+04 - 5.03e+04 | 2313 |
| WBTC / USDC | Ethereum | IN RANGE | 4.837e+04 | 4.725e+04 - 5.159e+04 | 4.685e+04 - 4.99e+04 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.838e+04 | 4.708e+04 - 5.129e+04 | 4.625e+04 - 5.052e+04 | 2314 |
| AAVE / WETH | Ethereum | IN RANGE | 93.41 | 90.29 - 96.84 | 90.16 - 96.67 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.818e+04 | 4.759e+04 - 5.088e+04 | 4.657e+04 - 4.98e+04 | 2315 |
| WBTC / WETH | Ethereum | IN RANGE | 4.854e+04 | 4.697e+04 - 5.083e+04 | 4.724e+04 - 4.985e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,557 | 1,526 - 1,612 | 1,515 - 1,599 | 2316 |
| UNI / WETH | Ethereum | RE-RANGE | 4.487 | 4.281 - 4.716 | 4.268 - 4.706 | 2317 |
| WETH / USDC | Ethereum | RE-RANGE | 1,556 | 1,529 - 1,616 | 1,514 - 1,598 | 2318 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.837e+04 | 4.685e+04 - 5.118e+04 | 4.654e+04 - 5.02e+04 | 2319 |
| NVDAc / WETH | Base | RE-RANGE | 139.3 | 136.5 - 146 | 135.4 - 143.1 | 2320 |
| cbZEC / USDC | Base | IN RANGE | 784.2 | 735.6 - 882.1 | 743 - 825.5 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **WETH / DAI** - price within 20% of width of lower edge (0.11%)
- **cbBTC / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / USDT** - price within 20% of width of lower edge (1.24%); outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
