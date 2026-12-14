# StarPool monitor run

- Run at: 2026-12-14T16:05:23+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 14
- IN RANGE (silent): 5
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 2
  - deferred: NVDAc / USDC, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,456 | 1,408 - 1,498 | 1,408 - 1,504 | - |
| LINK / WETH | Ethereum | IN RANGE | 7.184 | 6.98 - 7.472 | 6.976 - 7.393 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.687e+04 | 4.48e+04 - 4.905e+04 | 4.469e+04 - 4.904e+04 | 549 |
| USDC / USDT | Ethereum | IN RANGE | 0.9967 | 0.9731 - 1.021 | 0.9725 - 1.021 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.697e+04 | 4.599e+04 - 4.859e+04 | 4.561e+04 - 4.833e+04 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.688e+04 | 4.584e+04 - 4.99e+04 | 4.506e+04 - 4.87e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,457 | 1,413 - 1,499 | 1,412 - 1,502 | 550 |
| WETH / DAI | Ethereum | RE-RANGE | 1,457 | 1,419 - 1,492 | 1,419 - 1,495 | 551 |
| cbBTC / WETH | Base | RE-RANGE | 4.694e+04 | 4.565e+04 - 4.819e+04 | 4.566e+04 - 4.822e+04 | 552 |
| WETH / USDT | Ethereum | RE-RANGE | 1,460 | 1,415 - 1,498 | 1,417 - 1,503 | 553 |
| WETH / USDC | Ethereum | RE-RANGE | 1,457 | 1,408 - 1,500 | 1,409 - 1,506 | 554 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.696e+04 | 4.572e+04 - 4.822e+04 | 4.565e+04 - 4.826e+04 | 555 |
| ADI / USDC | Ethereum | RE-RANGE | 6.952 | 6.762 - 7.143 | 6.769 - 7.135 | 556 |
| UNI / WETH | Ethereum | RE-RANGE | 3.992 | 3.85 - 4.205 | 3.816 - 4.167 | 557 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.696e+04 | 4.571e+04 - 4.823e+04 | 4.564e+04 - 4.827e+04 | 558 |
| AAVE / WETH | Ethereum | RE-RANGE | 88.04 | 85.37 - 93.92 | 83.54 - 92.54 | 559 |
| ANTc / USDC | Base | RE-RANGE | 128.2 | 109.3 - 124.5 | 119.2 - 137.2 | 560 |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 128.2 | 122.7 - 133.4 | 122.9 - 133.6 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 691.4 | 679 - 785.9 | 647.7 - 735.1 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **ADI / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **ANTc / USDC** - price above upper edge (128.2 vs 109.3-124.5); outlook flipped bearish
- **NVDAc / USDC** - outlook flipped bearish
- **cbZEC / USDC** - price within 20% of width of lower edge (1.79%)

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
