# StarPool monitor run

- Run at: 2026-12-27T18:58:53+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 9
- IN RANGE (silent): 10
- Suppressed by 2h dedupe: 0
- Alerts sent: 9
- Alerts deferred by cap (12): 0

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | IN RANGE | 1,606 | 1,506 - 1,632 | 1,559 - 1,652 | - |
| WETH / USDC | Ethereum | IN RANGE | 1,605 | 1,519 - 1,647 | 1,562 - 1,649 | - |
| WETH / DAI | Ethereum | IN RANGE | 1,608 | 1,550 - 1,632 | 1,571 - 1,646 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,607 | 1,509 - 1,631 | 1,563 - 1,652 | 2293 |
| WETH / USDT | Ethereum | RE-RANGE | 1,605 | 1,531 - 1,621 | 1,564 - 1,647 | 2294 |
| WBTC / WETH | Ethereum | IN RANGE | 5.016e+04 | 4.685e+04 - 5.118e+04 | 4.843e+04 - 5.189e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9981 | 0.9735 - 1.021 | 0.9725 - 1.024 | - |
| cbBTC / WETH | Base | IN RANGE | 5.005e+04 | 4.733e+04 - 5.158e+04 | 4.846e+04 - 5.165e+04 | - |
| WBTC / USDC | Ethereum | IN RANGE | 5.017e+04 | 4.725e+04 - 5.159e+04 | 4.877e+04 - 5.157e+04 | - |
| WBTC / WETH | Ethereum | IN RANGE | 5.004e+04 | 4.697e+04 - 5.083e+04 | 4.853e+04 - 5.156e+04 | - |
| UNI / WETH | Ethereum | RE-RANGE | 4.612 | 4.469 - 4.831 | 4.402 - 4.822 | 2295 |
| AAVE / WETH | Ethereum | RE-RANGE | 96.66 | 88.53 - 98 | 92.77 - 100.5 | 2296 |
| EURCV / USDC | Ethereum | RE-RANGE | 1.068 | 1.062 - 1.086 | 1.056 - 1.08 | 2297 |
| cbBTC / WETH | Base | RE-RANGE | 5.016e+04 | 4.651e+04 - 5.162e+04 | 4.804e+04 - 5.228e+04 | 2298 |
| WETH / USDC | Ethereum | RE-RANGE | 1,606 | 1,545 - 1,639 | 1,562 - 1,650 | 2299 |
| cbBTC / USDC | Base | RE-RANGE | 5.016e+04 | 4.674e+04 - 5.15e+04 | 4.821e+04 - 5.21e+04 | 2300 |
| NVDAc / WETH | Base | IN RANGE | 142.6 | 136.5 - 146 | 138.9 - 146.3 | - |
| cbZEC / USDC | Base | IN RANGE | 831.1 | 735.6 - 882.1 | 784.1 - 878.1 | - |
| NVDAc / USDC | Base | RE-RANGE | 142.3 | 133.8 - 147.4 | 135.5 - 149.2 | 2301 |

## Why each action fired

- **WETH / USDC** - price within 20% of width of upper edge (1.45%)
- **WETH / USDT** - price within 20% of width of upper edge (0.99%)
- **UNI / WETH** - outlook flipped bearish
- **AAVE / WETH** - price within 20% of width of upper edge (1.39%)
- **EURCV / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **NVDAc / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
