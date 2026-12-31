# StarPool monitor run

- Run at: 2026-12-31T23:36:44+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: WBTC / WETH, FLUID / WETH, ANTc / USDC, cbZEC / USDC, cbZEC / WETH, NVDAc / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,595 | 1,521 - 1,645 | 1,531 - 1,658 | 2449 |
| USDC / USDT | Ethereum | IN RANGE | 0.9946 | 0.9735 - 1.021 | 0.9709 - 1.018 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.921e+04 | 4.681e+04 - 5.142e+04 | 4.682e+04 - 5.159e+04 | 2450 |
| WETH / DAI | Ethereum | IN RANGE | 1,595 | 1,522 - 1,637 | 1,535 - 1,655 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,595 | 1,521 - 1,638 | 1,535 - 1,655 | 2451 |
| WETH / USDC | Ethereum | RE-RANGE | 1,596 | 1,521 - 1,640 | 1,535 - 1,656 | 2452 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.924e+04 | 4.702e+04 - 5.122e+04 | 4.718e+04 - 5.129e+04 | 2453 |
| LINK / WETH | Ethereum | RE-RANGE | 7.399 | 6.992 - 7.716 | 7.023 - 7.775 | 2454 |
| WETH / USDC | Ethereum | RE-RANGE | 1,595 | 1,518 - 1,645 | 1,529 - 1,661 | 2455 |
| WETH / USDT | Ethereum | RE-RANGE | 1,595 | 1,521 - 1,639 | 1,535 - 1,656 | 2456 |
| EURCV / USDC | Ethereum | RE-RANGE | 1.052 | 1.056 - 1.08 | 1.011 - 1.093 | 2457 |
| cbBTC / WETH | Base | RE-RANGE | 4.934e+04 | 4.732e+04 - 5.106e+04 | 4.742e+04 - 5.126e+04 | 2458 |
| UNI / WETH | Ethereum | RE-RANGE | 4.825 | 4.447 - 5.051 | 4.542 - 5.108 | 2459 |
| AAVE / WETH | Ethereum | RE-RANGE | 95.28 | 88.18 - 98.48 | 89.65 - 100.9 | 2460 |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.906e+04 | 4.727e+04 - 5.117e+04 | 4.712e+04 - 5.1e+04 | - |
| FLUID / WETH | Ethereum | RE-RANGE (deferred) | 1.372 | 0.8929 - 1.148 | 1.2 - 1.543 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 141.6 | 128.7 - 154.3 | 129.4 - 153.8 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 1,004 | 925.8 - 1,119 | 910.2 - 1,098 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 1,014 | 929.3 - 1,125 | 915.4 - 1,112 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 135.4 | 129.9 - 139.7 | 130.3 - 140.5 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **EURCV / USDC** - price below lower edge (1.052 vs 1.056-1.08); volatility regime shift: ATR 1.07% vs 0.54% at open (2.0x); outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
