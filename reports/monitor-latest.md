# StarPool monitor run

- Run at: 2026-12-31T01:07:48+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 19
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 7
  - deferred: UNI / WETH, WBTC / WETH, WBTC / USDC, NVDAc / WETH, ANTc / USDC, cbZEC / USDC, NVDAc / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,635 | 1,502 - 1,607 | 1,577 - 1,694 | 2411 |
| cbBTC / WETH | Base | RE-RANGE | 5.072e+04 | 4.664e+04 - 4.937e+04 | 4.899e+04 - 5.245e+04 | 2412 |
| cbBTC / USDC | Base | RE-RANGE | 5.096e+04 | 4.641e+04 - 5.012e+04 | 4.882e+04 - 5.311e+04 | 2413 |
| WETH / USDC | Ethereum | RE-RANGE | 1,635 | 1,505 - 1,603 | 1,579 - 1,692 | 2414 |
| USDC / USDT | Ethereum | IN RANGE | 0.9957 | 0.9735 - 1.021 | 0.9701 - 1.021 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,635 | 1,501 - 1,608 | 1,575 - 1,696 | 2415 |
| WBTC / WETH | Ethereum | RE-RANGE | 5.123e+04 | 4.697e+04 - 5.083e+04 | 4.949e+04 - 5.297e+04 | 2416 |
| WETH / USDC | Ethereum | RE-RANGE | 1,638 | 1,531 - 1,636 | 1,580 - 1,696 | 2417 |
| AAVE / WETH | Ethereum | RE-RANGE | 99.1 | 86.6 - 96.88 | 93.26 - 104.9 | 2418 |
| WETH / USDT | Ethereum | RE-RANGE | 1,635 | 1,504 - 1,604 | 1,579 - 1,692 | 2419 |
| WETH / DAI | Ethereum | RE-RANGE | 1,635 | 1,506 - 1,601 | 1,581 - 1,690 | 2420 |
| WBTC / USDT | Ethereum | RE-RANGE | 5.102e+04 | 4.705e+04 - 4.987e+04 | 4.931e+04 - 5.273e+04 | 2421 |
| LINK / WETH | Ethereum | RE-RANGE | 7.914 | 7.007 - 7.619 | 7.539 - 8.289 | 2422 |
| UNI / WETH | Ethereum | RE-RANGE (deferred) | 4.993 | 4.397 - 4.995 | 4.657 - 5.33 | - |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 5.115e+04 | 4.655e+04 - 5.001e+04 | 4.917e+04 - 5.314e+04 | - |
| WBTC / USDC | Ethereum | RE-RANGE (deferred) | 5.147e+04 | 4.667e+04 - 4.986e+04 | 4.957e+04 - 5.337e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 137 | 130.8 - 141.1 | 132.2 - 141.8 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 156.4 | 139.6 - 162 | 144.8 - 168 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 1,018 | 867.6 - 1,001 | 935.7 - 1,101 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 137.3 | 134.6 - 146.8 | 131.7 - 143 | - |

## Why each action fired

- **WETH / USDT** - price above upper edge (1,635 vs 1,502-1,607); outlook flipped bearish
- **cbBTC / WETH** - price above upper edge (5.072e+04 vs 4.664e+04-4.937e+04)
- **cbBTC / USDC** - price above upper edge (5.096e+04 vs 4.641e+04-5.012e+04); outlook flipped bearish
- **WETH / USDC** - price above upper edge (1,635 vs 1,505-1,603); outlook flipped bearish
- **WETH / USDC** - price above upper edge (1,635 vs 1,501-1,608); outlook flipped bearish
- **WBTC / WETH** - price above upper edge (5.123e+04 vs 4.697e+04-5.083e+04)
- **WETH / USDC** - price above upper edge (1,638 vs 1,531-1,636); outlook flipped bearish
- **AAVE / WETH** - price above upper edge (99.1 vs 86.6-96.88); outlook flipped bearish
- **WETH / USDT** - price above upper edge (1,635 vs 1,504-1,604); outlook flipped bearish
- **WETH / DAI** - price above upper edge (1,635 vs 1,506-1,601); outlook flipped bearish
- **WBTC / USDT** - price above upper edge (5.102e+04 vs 4.705e+04-4.987e+04); outlook flipped bearish
- **LINK / WETH** - price above upper edge (7.914 vs 7.007-7.619); outlook flipped bearish
- **UNI / WETH** - price within 20% of width of upper edge (0.03%); outlook flipped bearish
- **WBTC / WETH** - price above upper edge (5.115e+04 vs 4.655e+04-5.001e+04); outlook flipped bearish
- **WBTC / USDC** - price above upper edge (5.147e+04 vs 4.667e+04-4.986e+04); outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
