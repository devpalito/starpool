# StarPool monitor run

- Run at: 2026-12-30T11:54:46+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 16
- IN RANGE (silent): 4
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 4
  - deferred: NVDAc / WETH, cbZEC / WETH, cbZEC / USDC, ANTc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,584 | 1,486 - 1,592 | 1,532 - 1,636 | 2385 |
| WETH / USDC | Ethereum | RE-RANGE | 1,583 | 1,485 - 1,590 | 1,531 - 1,636 | 2386 |
| WETH / USDC | Ethereum | RE-RANGE | 1,584 | 1,488 - 1,591 | 1,536 - 1,631 | 2387 |
| WETH / DAI | Ethereum | RE-RANGE | 1,579 | 1,492 - 1,589 | 1,532 - 1,626 | 2388 |
| LINK / WETH | Ethereum | RE-RANGE | 7.603 | 7.112 - 7.679 | 7.297 - 7.909 | 2389 |
| cbBTC / USDC | Base | RE-RANGE | 4.881e+04 | 4.6e+04 - 5.002e+04 | 4.69e+04 - 5.071e+04 | 2390 |
| USDC / USDT | Ethereum | IN RANGE | 0.9972 | 0.9735 - 1.021 | 0.9733 - 1.021 | - |
| WBTC / USDC | Ethereum | IN RANGE | 4.874e+04 | 4.667e+04 - 4.986e+04 | 4.725e+04 - 5.024e+04 | - |
| AAVE / WETH | Ethereum | RE-RANGE | 92.98 | 86.1 - 95.35 | 87.85 - 98.11 | 2391 |
| cbBTC / WETH | Base | IN RANGE | 4.857e+04 | 4.664e+04 - 4.937e+04 | 4.729e+04 - 4.986e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,585 | 1,484 - 1,594 | 1,531 - 1,640 | 2392 |
| WBTC / WETH | Ethereum | IN RANGE | 4.878e+04 | 4.697e+04 - 5.083e+04 | 4.737e+04 - 5.019e+04 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,583 | 1,487 - 1,591 | 1,533 - 1,634 | 2393 |
| UNI / WETH | Ethereum | RE-RANGE | 4.673 | 4.197 - 4.804 | 4.415 - 4.931 | 2394 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.895e+04 | 4.652e+04 - 4.955e+04 | 4.758e+04 - 5.033e+04 | 2395 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.873e+04 | 4.625e+04 - 4.989e+04 | 4.702e+04 - 5.044e+04 | 2396 |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 140.4 | 135.3 - 146.4 | 135.4 - 145.5 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 938.3 | 811.4 - 908.9 | 881 - 995.6 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 947.7 | 808.3 - 908.2 | 885.3 - 1,010 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 150.7 | 137.8 - 162.1 | 138.7 - 162.6 | - |

## Why each action fired

- **WETH / USDT** - price within 20% of width of upper edge (0.53%); outlook flipped bearish
- **WETH / USDC** - price within 20% of width of upper edge (0.45%)
- **WETH / USDC** - price within 20% of width of upper edge (0.47%); outlook flipped bearish
- **WETH / DAI** - price within 20% of width of upper edge (0.65%)
- **LINK / WETH** - price within 20% of width of upper edge (1.01%)
- **cbBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of upper edge (0.56%); outlook flipped bearish
- **WETH / USDT** - price within 20% of width of upper edge (0.48%); outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WBTC / USDT** - price within 20% of width of upper edge (1.21%); outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
