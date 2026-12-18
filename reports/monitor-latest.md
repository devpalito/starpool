# StarPool monitor run

- Run at: 2026-12-18T22:46:24+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 17
- IN RANGE (silent): 3
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: MNT / USDe, NVDAc / USDC, ANTc / USDC, cbZEC / USDC, cbZEC / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.566e+04 | 4.266e+04 - 4.857e+04 | 4.262e+04 - 4.871e+04 | 1172 |
| WETH / USDC | Ethereum | IN RANGE | 1,514 | 1,383 - 1,564 | 1,428 - 1,600 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,514 | 1,421 - 1,577 | 1,430 - 1,598 | 1173 |
| USDC / USDT | Ethereum | IN RANGE | 0.9979 | 0.9731 - 1.021 | 0.9675 - 1.028 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.587e+04 | 4.356e+04 - 4.752e+04 | 4.378e+04 - 4.795e+04 | 1174 |
| WETH / DAI | Ethereum | IN RANGE | 1,517 | 1,413 - 1,580 | 1,435 - 1,598 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,512 | 1,424 - 1,575 | 1,431 - 1,592 | 1175 |
| LINK / WETH | Ethereum | RE-RANGE | 7.829 | 7.353 - 8.096 | 7.425 - 8.234 | 1176 |
| WETH / USDC | Ethereum | RE-RANGE | 1,514 | 1,417 - 1,577 | 1,429 - 1,600 | 1177 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.586e+04 | 4.368e+04 - 4.761e+04 | 4.4e+04 - 4.772e+04 | 1178 |
| cbBTC / WETH | Base | RE-RANGE | 4.547e+04 | 4.32e+04 - 4.768e+04 | 4.311e+04 - 4.782e+04 | 1179 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.587e+04 | 4.346e+04 - 4.762e+04 | 4.367e+04 - 4.807e+04 | 1180 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.573e+04 | 4.344e+04 - 4.781e+04 | 4.345e+04 - 4.802e+04 | 1181 |
| AAVE / WETH | Ethereum | RE-RANGE | 96.25 | 89.56 - 99.48 | 90.88 - 101.6 | 1182 |
| UNI / WETH | Ethereum | RE-RANGE | 4.41 | 3.941 - 4.34 | 4.171 - 4.649 | 1183 |
| MNT / USDe | Ethereum | RE-RANGE (deferred) | 0.1989 | 0.1715 - 0.2205 | 0.1741 - 0.2238 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 141.1 | 126.2 - 143.9 | 131.8 - 150.3 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 153.6 | 129.8 - 161.3 | 136.2 - 171 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 667.9 | 611.4 - 725.4 | 609.1 - 726.6 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 669.6 | 620.4 - 718.7 | 619.2 - 720 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **UNI / WETH** - price above upper edge (4.41 vs 3.941-4.34); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
