# StarPool monitor run

- Run at: 2026-12-30T19:35:03+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 15
- IN RANGE (silent): 5
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 3
  - deferred: ANTc / USDC, cbZEC / USDC, cbZEC / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,554 | 1,531 - 1,636 | 1,503 - 1,605 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,555 | 1,532 - 1,636 | 1,502 - 1,607 | 2397 |
| WETH / USDC | Ethereum | RE-RANGE | 1,554 | 1,536 - 1,631 | 1,505 - 1,603 | 2398 |
| cbBTC / USDC | Base | RE-RANGE | 4.827e+04 | 4.69e+04 - 5.071e+04 | 4.641e+04 - 5.012e+04 | 2399 |
| cbBTC / WETH | Base | IN RANGE | 4.84e+04 | 4.664e+04 - 4.937e+04 | 4.711e+04 - 4.969e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 1.001 | 0.9735 - 1.021 | 0.9769 - 1.025 | - |
| WBTC / USDC | Ethereum | IN RANGE | 4.846e+04 | 4.667e+04 - 4.986e+04 | 4.692e+04 - 5e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,554 | 1,531 - 1,640 | 1,501 - 1,608 | 2400 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.74 | 87.85 - 98.11 | 86.6 - 96.88 | 2401 |
| WBTC / WETH | Ethereum | IN RANGE | 4.823e+04 | 4.697e+04 - 5.083e+04 | 4.68e+04 - 4.965e+04 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,554 | 1,533 - 1,634 | 1,504 - 1,604 | 2402 |
| LINK / WETH | Ethereum | RE-RANGE | 7.313 | 7.297 - 7.909 | 7.007 - 7.619 | 2403 |
| UNI / WETH | Ethereum | RE-RANGE | 4.696 | 4.415 - 4.931 | 4.397 - 4.995 | 2404 |
| WETH / DAI | Ethereum | RE-RANGE | 1,554 | 1,532 - 1,626 | 1,506 - 1,601 | 2405 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.846e+04 | 4.758e+04 - 5.033e+04 | 4.705e+04 - 4.987e+04 | 2406 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.828e+04 | 4.702e+04 - 5.044e+04 | 4.655e+04 - 5.001e+04 | 2407 |
| NVDAc / WETH | Base | RE-RANGE | 135.9 | 135.4 - 145.5 | 130.8 - 141.1 | 2408 |
| ANTc / USDC | Base | RE-RANGE (deferred) | 150.8 | 138.7 - 162.6 | 139.6 - 162 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 934.4 | 885.3 - 1,010 | 867.6 - 1,001 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 936 | 881 - 995.6 | 872.8 - 999.3 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (1.17%); outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **LINK / WETH** - price within 20% of width of lower edge (0.23%); outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
