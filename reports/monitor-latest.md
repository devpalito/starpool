# StarPool monitor run

- Run at: 2026-12-31T18:00:44+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 19
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 7
  - deferred: UNI / WETH, WBTC / USDC, WBTC / WETH, NVDAc / WETH, ANTc / USDC, cbZEC / USDC, cbZEC / WETH

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,583 | 1,580 - 1,696 | 1,521 - 1,645 | 2435 |
| cbBTC / USDC | Base | RE-RANGE | 4.911e+04 | 4.893e+04 - 5.314e+04 | 4.681e+04 - 5.142e+04 | 2436 |
| WETH / USDC | Ethereum | RE-RANGE | 1,580 | 1,580 - 1,691 | 1,521 - 1,638 | 2437 |
| USDC / USDT | Ethereum | IN RANGE | 1.001 | 0.9735 - 1.021 | 0.9758 - 1.026 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,580 | 1,577 - 1,690 | 1,521 - 1,640 | 2438 |
| WETH / USDC | Ethereum | RE-RANGE | 1,581 | 1,579 - 1,698 | 1,518 - 1,645 | 2439 |
| WETH / USDT | Ethereum | RE-RANGE | 1,580 | 1,583 - 1,692 | 1,521 - 1,639 | 2440 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.912e+04 | 4.909e+04 - 5.291e+04 | 4.702e+04 - 5.122e+04 | 2441 |
| AAVE / WETH | Ethereum | RE-RANGE | 93.33 | 91.55 - 101.5 | 88.18 - 98.48 | 2442 |
| cbBTC / WETH | Base | RE-RANGE | 4.919e+04 | 4.948e+04 - 5.276e+04 | 4.732e+04 - 5.106e+04 | 2443 |
| WETH / DAI | Ethereum | RE-RANGE | 1,580 | 1,578 - 1,684 | 1,522 - 1,637 | 2444 |
| LINK / WETH | Ethereum | RE-RANGE | 7.354 | 7.372 - 8.041 | 6.992 - 7.716 | 2445 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.914e+04 | 4.905e+04 - 5.255e+04 | 4.729e+04 - 5.1e+04 | 2446 |
| UNI / WETH | Ethereum | RE-RANGE (deferred) | 4.749 | 4.661 - 5.231 | 4.447 - 5.051 | - |
| WBTC / USDC | Ethereum | RE-RANGE (deferred) | 4.914e+04 | 4.893e+04 - 5.267e+04 | 4.709e+04 - 5.118e+04 | - |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.922e+04 | 4.899e+04 - 5.255e+04 | 4.727e+04 - 5.117e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 134.8 | 131.4 - 140.9 | 129.9 - 139.7 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 141.5 | 144.8 - 168 | 128.7 - 154.3 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 1,022 | 952.9 - 1,124 | 925.8 - 1,119 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 1,027 | 969.6 - 1,147 | 929.3 - 1,125 | - |

## Why each action fired

- **WETH / USDT** - price within 20% of width of lower edge (0.19%); outlook flipped bearish
- **cbBTC / USDC** - price within 20% of width of lower edge (0.36%); outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (0.01%); outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (0.19%); outlook flipped bearish
- **WETH / USDC** - price within 20% of width of lower edge (0.15%); outlook flipped bearish
- **WETH / USDT** - price below lower edge (1,580 vs 1,583-1,692); outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of lower edge (0.05%); outlook flipped bearish
- **AAVE / WETH** - price within 20% of width of lower edge (1.92%); outlook flipped bearish
- **cbBTC / WETH** - price below lower edge (4.919e+04 vs 4.948e+04-5.276e+04); outlook flipped bearish
- **WETH / DAI** - price within 20% of width of lower edge (0.13%); outlook flipped bearish
- **LINK / WETH** - price below lower edge (7.354 vs 7.372-8.041); outlook flipped bearish
- **WBTC / USDT** - price within 20% of width of lower edge (0.19%); outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
