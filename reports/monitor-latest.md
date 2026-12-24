# StarPool monitor run

- Run at: 2026-12-24T03:02:02+00:00
- Positions checked: 18
- NEW POSITION: 0
- RE-RANGE: 14
- IN RANGE (silent): 4
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 2
  - deferred: cbZEC / WETH, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,533 | 1,452 - 1,594 | 1,460 - 1,606 | 1881 |
| WETH / USDC | Ethereum | IN RANGE | 1,533 | 1,449 - 1,592 | 1,458 - 1,608 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.715e+04 | 4.448e+04 - 4.969e+04 | 4.436e+04 - 4.993e+04 | 1882 |
| USDC / USDT | Ethereum | IN RANGE | 0.998 | 0.9731 - 1.021 | 0.9716 - 1.024 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.713e+04 | 4.436e+04 - 4.947e+04 | 4.446e+04 - 4.979e+04 | 1883 |
| cbBTC / WETH | Base | IN RANGE | 4.7e+04 | 4.486e+04 - 4.947e+04 | 4.459e+04 - 4.94e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,533 | 1,449 - 1,598 | 1,457 - 1,609 | 1884 |
| WETH / USDT | Ethereum | RE-RANGE | 1,531 | 1,452 - 1,593 | 1,459 - 1,602 | 1885 |
| WBTC / WETH | Ethereum | IN RANGE | 4.699e+04 | 4.514e+04 - 4.939e+04 | 4.47e+04 - 4.928e+04 | - |
| UNI / WETH | Ethereum | RE-RANGE | 4.367 | 4.155 - 4.651 | 4.113 - 4.622 | 1886 |
| WETH / DAI | Ethereum | RE-RANGE | 1,533 | 1,459 - 1,584 | 1,464 - 1,602 | 1887 |
| ants / USDC | Base | RE-RANGE | 0.413 | 0.3295 - 0.395 | 0.3748 - 0.4512 | 1888 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.715e+04 | 4.444e+04 - 4.919e+04 | 4.469e+04 - 4.96e+04 | 1889 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.85 | 87.56 - 97.25 | 86.86 - 96.83 | 1890 |
| WETH / USDC | Ethereum | RE-RANGE | 1,532 | 1,447 - 1,596 | 1,456 - 1,608 | 1891 |
| USDm / USDC | Base | RE-RANGE | 1.004 | 0.9687 - 1.022 | 0.9771 - 1.031 | 1892 |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 702.8 | 615.3 - 786.2 | 617.3 - 788.2 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 697.5 | 610.3 - 784.7 | 610.3 - 784.7 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **ants / USDC** - price above upper edge (0.413 vs 0.3295-0.395); outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **USDm / USDC** - outlook flipped bearish
- **cbZEC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
