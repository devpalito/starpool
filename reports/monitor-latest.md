# StarPool monitor run

- Run at: 2026-12-27T23:51:30+00:00
- Positions checked: 17
- NEW POSITION: 0
- RE-RANGE: 9
- IN RANGE (silent): 8
- Suppressed by 2h dedupe: 0
- Alerts sent: 9
- Alerts deferred by cap (12): 0

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,573 | 1,519 - 1,647 | 1,532 - 1,615 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,572 | 1,563 - 1,652 | 1,529 - 1,616 | 2302 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.924e+04 | 4.362e+04 - 4.768e+04 | 4.759e+04 - 5.088e+04 | 2303 |
| WETH / DAI | Ethereum | IN RANGE | 1,572 | 1,550 - 1,632 | 1,535 - 1,608 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,569 | 1,564 - 1,647 | 1,529 - 1,609 | 2304 |
| WBTC / WETH | Ethereum | IN RANGE | 4.918e+04 | 4.685e+04 - 5.118e+04 | 4.745e+04 - 5.091e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.997 | 0.9735 - 1.021 | 0.9715 - 1.022 | - |
| cbBTC / WETH | Base | IN RANGE | 4.939e+04 | 4.733e+04 - 5.158e+04 | 4.779e+04 - 5.099e+04 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,574 | 1,506 - 1,632 | 1,530 - 1,618 | 2305 |
| AAVE / WETH | Ethereum | RE-RANGE | 93.56 | 92.77 - 100.5 | 90.29 - 96.84 | 2306 |
| WBTC / USDC | Ethereum | IN RANGE | 4.919e+04 | 4.725e+04 - 5.159e+04 | 4.777e+04 - 5.062e+04 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.916e+04 | 4.697e+04 - 5.083e+04 | 4.773e+04 - 5.058e+04 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.919e+04 | 4.804e+04 - 5.228e+04 | 4.708e+04 - 5.129e+04 | 2307 |
| UNI / WETH | Ethereum | RE-RANGE | 4.499 | 4.402 - 4.822 | 4.281 - 4.716 | 2308 |
| WETH / USDC | Ethereum | RE-RANGE | 1,569 | 1,562 - 1,650 | 1,526 - 1,612 | 2309 |
| cbBTC / USDC | Base | RE-RANGE | 4.917e+04 | 4.821e+04 - 5.21e+04 | 4.725e+04 - 5.108e+04 | 2310 |
| NVDAc / WETH | Base | IN RANGE | 142 | 136.5 - 146 | 138.4 - 145.6 | - |

## Why each action fired

- **WETH / USDC** - price within 20% of width of lower edge (0.62%)
- **WBTC / USDT** - price above upper edge (4.924e+04 vs 4.362e+04-4.768e+04)
- **WETH / USDT** - price within 20% of width of lower edge (0.33%)
- **WETH / USDT** - outlook flipped bearish
- **AAVE / WETH** - price within 20% of width of lower edge (0.85%)
- **cbBTC / WETH** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (0.47%); outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
