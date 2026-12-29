# StarPool monitor run

- Run at: 2026-12-29T03:04:03+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 15
- IN RANGE (silent): 5
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 3
  - deferred: NVDAc / WETH, NVDAc / USDC, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,571 | 1,497 - 1,582 | 1,525 - 1,617 | 2335 |
| WETH / USDC | Ethereum | RE-RANGE | 1,571 | 1,497 - 1,581 | 1,524 - 1,618 | 2336 |
| cbBTC / WETH | Base | IN RANGE | 4.881e+04 | 4.733e+04 - 5.158e+04 | 4.739e+04 - 5.024e+04 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.883e+04 | 4.674e+04 - 5.017e+04 | 4.704e+04 - 5.062e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9961 | 0.9735 - 1.021 | 0.9719 - 1.02 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.88e+04 | 4.663e+04 - 5.032e+04 | 4.677e+04 - 5.084e+04 | 2337 |
| WBTC / WETH | Ethereum | IN RANGE | 4.883e+04 | 4.697e+04 - 5.083e+04 | 4.744e+04 - 5.023e+04 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.889e+04 | 4.628e+04 - 5.064e+04 | 4.647e+04 - 5.13e+04 | 2338 |
| AAVE / WETH | Ethereum | RE-RANGE | 96.92 | 88.63 - 95.79 | 92.68 - 101.2 | 2339 |
| WETH / USDC | Ethereum | RE-RANGE | 1,577 | 1,494 - 1,584 | 1,527 - 1,626 | 2340 |
| UNI / WETH | Ethereum | RE-RANGE | 4.687 | 4.268 - 4.706 | 4.45 - 4.923 | 2341 |
| WETH / DAI | Ethereum | RE-RANGE | 1,577 | 1,506 - 1,576 | 1,536 - 1,617 | 2342 |
| WETH / USDT | Ethereum | RE-RANGE | 1,572 | 1,497 - 1,581 | 1,526 - 1,618 | 2343 |
| WETH / USDC | Ethereum | RE-RANGE | 1,571 | 1,495 - 1,583 | 1,522 - 1,619 | 2344 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.903e+04 | 4.701e+04 - 4.98e+04 | 4.751e+04 - 5.054e+04 | 2345 |
| SHFL / USDC | Ethereum | RE-RANGE | 0.3004 | 0.2597 - 0.3339 | 0.2629 - 0.338 | 2346 |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 142.7 | 136.4 - 145.2 | 137.9 - 147.6 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 142.2 | 134 - 148.4 | 136.3 - 148 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 154.3 | 142.7 - 164.2 | 143.9 - 164.7 | - |
| cbZEC / USDC | Base | IN RANGE | 821.1 | 735.6 - 882.1 | 777.5 - 864.7 | - |

## Why each action fired

- **WETH / USDT** - price within 20% of width of upper edge (0.71%); outlook flipped bearish
- **WETH / USDC** - price within 20% of width of upper edge (0.63%)
- **cbBTC / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - price above upper edge (96.92 vs 88.63-95.79); outlook flipped bearish
- **WETH / USDC** - price within 20% of width of upper edge (0.47%); outlook flipped bearish
- **UNI / WETH** - price within 20% of width of upper edge (0.41%); outlook flipped bearish
- **WETH / DAI** - price above upper edge (1,577 vs 1,506-1,576); outlook flipped bearish
- **WETH / USDT** - price within 20% of width of upper edge (0.59%); outlook flipped bearish
- **WETH / USDC** - price within 20% of width of upper edge (0.80%); outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
