# StarPool monitor run

- Run at: 2026-12-18T16:49:21+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 17
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: WETH / USDC, MNT / USDe, ANTc / USDC, cbZEC / USDC, cbZEC / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.547e+04 | 4.223e+04 - 4.83e+04 | 4.244e+04 - 4.849e+04 | 1136 |
| WETH / USDC | Ethereum | IN RANGE | 1,494 | 1,383 - 1,564 | 1,404 - 1,583 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9953 | 0.9731 - 1.021 | 0.966 - 1.025 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,497 | 1,385 - 1,554 | 1,413 - 1,580 | 1137 |
| WETH / USDC | Ethereum | RE-RANGE | 1,494 | 1,387 - 1,566 | 1,407 - 1,581 | 1138 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.562e+04 | 4.267e+04 - 4.765e+04 | 4.331e+04 - 4.794e+04 | 1139 |
| LINK / WETH | Ethereum | RE-RANGE | 7.694 | 7.308 - 8.051 | 7.325 - 8.062 | 1140 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.546e+04 | 4.277e+04 - 4.729e+04 | 4.329e+04 - 4.764e+04 | 1141 |
| cbBTC / WETH | Base | RE-RANGE | 4.562e+04 | 4.286e+04 - 4.753e+04 | 4.326e+04 - 4.798e+04 | 1142 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.527e+04 | 4.316e+04 - 4.72e+04 | 4.335e+04 - 4.72e+04 | 1143 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.546e+04 | 4.274e+04 - 4.741e+04 | 4.319e+04 - 4.774e+04 | 1144 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.551e+04 | 4.278e+04 - 4.758e+04 | 4.314e+04 - 4.788e+04 | 1145 |
| WETH / USDT | Ethereum | RE-RANGE | 1,492 | 1,392 - 1,566 | 1,408 - 1,577 | 1146 |
| AAVE / WETH | Ethereum | RE-RANGE | 95.65 | 87.63 - 97.26 | 90.52 - 100.8 | 1147 |
| WETH / USDC | Ethereum | RE-RANGE (deferred) | 1,498 | 1,382 - 1,563 | 1,408 - 1,588 | - |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.1958 | 0.1688 - 0.217 | 0.1713 - 0.2203 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 140.5 | 126.5 - 155.8 | 125.4 - 155.6 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 670.5 | 594.4 - 706.6 | 613.3 - 727.7 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 670.5 | 595 - 683.6 | 621.1 - 719.9 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - price within 20% of width of upper edge (1.69%); outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
