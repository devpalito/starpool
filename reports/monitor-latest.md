# StarPool monitor run

- Run at: 2026-12-14T17:48:25+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 14
- IN RANGE (silent): 6
- Suppressed by 2h dedupe: 10
- Alerts sent: 4
- Alerts deferred by cap (12): 0

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,445 | 1,408 - 1,498 | 1,395 - 1,496 | - |
| ADI / USDC | Ethereum | IN RANGE | 6.951 | 6.769 - 7.135 | 6.762 - 7.141 | - |
| WETH / USDT | Ethereum | IN RANGE | 1,442 | 1,417 - 1,503 | 1,395 - 1,489 | - |
| LINK / WETH | Ethereum | IN RANGE | 7.1 | 6.98 - 7.472 | 6.873 - 7.326 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.68e+04 | 4.469e+04 - 4.904e+04 | 4.454e+04 - 4.906e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9978 | 0.9731 - 1.021 | 0.9723 - 1.023 | - |
| WBTC / WETH | Ethereum | RE-RANGE | 4.645e+04 | 4.599e+04 - 4.859e+04 | 4.507e+04 - 4.783e+04 | 561 |
| WBTC / WETH | Ethereum | IN RANGE | 4.681e+04 | 4.584e+04 - 4.99e+04 | 4.498e+04 - 4.864e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,441 | 1,412 - 1,502 | 1,394 - 1,489 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.675e+04 | 4.566e+04 - 4.822e+04 | 4.547e+04 - 4.804e+04 | - |
| WETH / DAI | Ethereum | RE-RANGE | 1,445 | 1,419 - 1,495 | 1,405 - 1,484 | - |
| UNI / WETH | Ethereum | RE-RANGE | 3.948 | 3.816 - 4.167 | 3.782 - 4.115 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,447 | 1,409 - 1,506 | 1,396 - 1,497 | - |
| AAVE / WETH | Ethereum | RE-RANGE | 87.58 | 83.54 - 92.54 | 83.24 - 91.93 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.663e+04 | 4.565e+04 - 4.826e+04 | 4.526e+04 - 4.8e+04 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.663e+04 | 4.564e+04 - 4.827e+04 | 4.527e+04 - 4.799e+04 | - |
| NVDAc / WETH | Base | RE-RANGE | 124.8 | 123.3 - 133.4 | 120.1 - 129.6 | 562 |
| NVDAc / USDC | Base | RE-RANGE | 125.5 | 122.9 - 133.6 | 119.7 - 131.4 | 563 |
| ANTc / USDC | Base | RE-RANGE | 126.8 | 119.2 - 137.2 | 118.1 - 135.5 | - |
| cbZEC / USDC | Base | RE-RANGE | 684.8 | 647.7 - 735.1 | 642.3 - 727.2 | 564 |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of lower edge (1.00%)
- **WETH / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **NVDAc / WETH** - price within 20% of width of lower edge (1.26%)
- **ANTc / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
