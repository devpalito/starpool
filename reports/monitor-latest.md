# StarPool monitor run

- Run at: 2027-01-01T06:47:45+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 17
- IN RANGE (silent): 3
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: FLUID / WETH, cbZEC / USDC, ANTc / USDC, cbZEC / WETH, NVDAc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDC | Ethereum | IN RANGE | 1,602 | 1,535 - 1,656 | 1,538 - 1,666 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9987 | 0.9735 - 1.021 | 0.9749 - 1.022 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,602 | 1,531 - 1,658 | 1,536 - 1,669 | 2461 |
| LINK / WETH | Ethereum | RE-RANGE | 7.452 | 7.023 - 7.775 | 7.109 - 7.795 | 2462 |
| cbBTC / USDC | Base | RE-RANGE | 4.938e+04 | 4.682e+04 - 5.159e+04 | 4.687e+04 - 5.189e+04 | 2463 |
| cbBTC / WETH | Base | IN RANGE | 4.915e+04 | 4.742e+04 - 5.126e+04 | 4.706e+04 - 5.123e+04 | - |
| EURCV / USDC | Ethereum | RE-RANGE | 1.055 | 1.011 - 1.093 | 1.015 - 1.095 | 2464 |
| WETH / USDC | Ethereum | RE-RANGE | 1,602 | 1,529 - 1,661 | 1,535 - 1,669 | 2465 |
| WETH / USDC | Ethereum | RE-RANGE | 1,602 | 1,535 - 1,655 | 1,539 - 1,664 | 2466 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.92e+04 | 4.712e+04 - 5.1e+04 | 4.724e+04 - 5.116e+04 | 2467 |
| UNI / WETH | Ethereum | RE-RANGE | 4.837 | 4.542 - 5.108 | 4.579 - 5.096 | 2468 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.943e+04 | 4.718e+04 - 5.129e+04 | 4.726e+04 - 5.159e+04 | 2469 |
| WETH / USDT | Ethereum | RE-RANGE | 1,603 | 1,535 - 1,656 | 1,539 - 1,666 | 2470 |
| WETH / DAI | Ethereum | RE-RANGE | 1,603 | 1,522 - 1,637 | 1,546 - 1,659 | 2471 |
| AAVE / WETH | Ethereum | RE-RANGE | 93.82 | 89.65 - 100.9 | 88.2 - 99.44 | 2472 |
| FLUID / WETH | Ethereum | RE-RANGE (deferred) | 1.292 | 1.2 - 1.543 | 1.131 - 1.454 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 1,024 | 910.2 - 1,098 | 938.5 - 1,109 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 144.5 | 129.4 - 153.8 | 132.9 - 156.1 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 1,024 | 915.4 - 1,112 | 930.8 - 1,117 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 135.3 | 130.5 - 141.4 | 129.7 - 141 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **EURCV / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
