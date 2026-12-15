# StarPool monitor run

- Run at: 2026-12-15T19:37:25+00:00
- Positions checked: 20
- NEW POSITION: 1
- RE-RANGE: 18
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 7
  - deferred: WBTC / WETH, WETH / USDC, KCS / WETH, NVDAc / WETH, cbZEC / WETH, ANTc / USDC, NVDAc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.562e+04 | 4.234e+04 - 4.733e+04 | 4.304e+04 - 4.821e+04 | 705 |
| WETH / USDC | Ethereum | RE-RANGE | 1,413 | 1,331 - 1,441 | 1,353 - 1,472 | 706 |
| USDC / USDT | Ethereum | IN RANGE | 0.9983 | 0.9731 - 1.021 | 0.9707 - 1.026 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.565e+04 | 4.32e+04 - 4.648e+04 | 4.393e+04 - 4.737e+04 | 707 |
| AAVE / WETH | Ethereum | RE-RANGE | 87.48 | 82.52 - 89.04 | 84.13 - 90.83 | 708 |
| LINK / WETH | Ethereum | RE-RANGE | 7.177 | 6.677 - 7.172 | 6.898 - 7.457 | 709 |
| cbBTC / WETH | Base | RE-RANGE | 4.533e+04 | 4.311e+04 - 4.664e+04 | 4.342e+04 - 4.723e+04 | 710 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.558e+04 | 4.274e+04 - 4.697e+04 | 4.338e+04 - 4.779e+04 | 711 |
| WETH / USDC | Ethereum | RE-RANGE | 1,414 | 1,323 - 1,451 | 1,346 - 1,481 | 712 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.566e+04 | 4.293e+04 - 4.686e+04 | 4.359e+04 - 4.774e+04 | 713 |
| UNI / WETH | Ethereum | RE-RANGE | 3.94 | 3.651 - 3.982 | 3.755 - 4.124 | 714 |
| WETH / USDT | Ethereum | RE-RANGE | 1,413 | 1,327 - 1,445 | 1,349 - 1,476 | 715 |
| WETH / DAI | Ethereum | RE-RANGE | 1,412 | 1,332 - 1,441 | 1,354 - 1,471 | 716 |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.516e+04 | 4.308e+04 - 4.663e+04 | 4.329e+04 - 4.703e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE (deferred) | 1,414 | 1,321 - 1,453 | 1,344 - 1,485 | - |
| KCS / WETH | Ethereum | NEW POSITION (deferred) | 2.794 | - | 2.445 - 3.143 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 120.7 | 115.5 - 125.6 | 115.5 - 126 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 636.6 | 568.9 - 656.9 | 588.1 - 685.1 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 127.8 | 119 - 144 | 115.3 - 140.3 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 120 | 114.4 - 127.7 | 113.1 - 126.9 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **LINK / WETH** - price above upper edge (7.177 vs 6.677-7.172); outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **UNI / WETH** - price within 20% of width of upper edge (1.07%); outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
