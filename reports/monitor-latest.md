# StarPool monitor run

- Run at: 2026-12-25T01:09:04+00:00
- Positions checked: 19
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: WBTC / USDC, AAVE / WETH, WBTC / WETH, NVDAc / WETH, cbZEC / WETH, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,560 | 1,484 - 1,624 | 1,493 - 1,626 | 2011 |
| cbBTC / WETH | Base | IN RANGE | 4.949e+04 | 4.677e+04 - 5.191e+04 | 4.689e+04 - 5.208e+04 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.929e+04 | 4.59e+04 - 5.192e+04 | 4.619e+04 - 5.239e+04 | 2012 |
| cbBTC / USDC | Base | RE-RANGE | 4.934e+04 | 4.592e+04 - 5.171e+04 | 4.643e+04 - 5.225e+04 | 2013 |
| WETH / USDC | Ethereum | RE-RANGE | 1,560 | 1,480 - 1,624 | 1,492 - 1,629 | 2014 |
| WETH / USDC | Ethereum | RE-RANGE | 1,560 | 1,480 - 1,634 | 1,485 - 1,635 | 2015 |
| WETH / USDT | Ethereum | RE-RANGE | 1,560 | 1,481 - 1,626 | 1,490 - 1,630 | 2016 |
| WETH / USDC | Ethereum | RE-RANGE | 1,561 | 1,479 - 1,627 | 1,490 - 1,632 | 2017 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.936e+04 | 4.619e+04 - 5.152e+04 | 4.679e+04 - 5.193e+04 | 2018 |
| WETH / DAI | Ethereum | RE-RANGE | 1,562 | 1,481 - 1,623 | 1,492 - 1,632 | 2019 |
| LINK / WETH | Ethereum | RE-RANGE | 7.955 | 7.409 - 8.121 | 7.567 - 8.344 | 2020 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.937e+04 | 4.481e+04 - 4.916e+04 | 4.705e+04 - 5.168e+04 | 2021 |
| USDC / USDT | Ethereum | RE-RANGE | 0.9978 | 0.9731 - 1.021 | 0.9735 - 1.022 | 2022 |
| WBTC / USDC | Ethereum | RE-RANGE (deferred) | 4.937e+04 | 4.636e+04 - 5.148e+04 | 4.687e+04 - 5.186e+04 | - |
| AAVE / WETH | Ethereum | RE-RANGE (deferred) | 94.01 | 88.46 - 99.16 | 88.88 - 99.15 | - |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.938e+04 | 4.667e+04 - 5.135e+04 | 4.707e+04 - 5.168e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 140.8 | 135.2 - 147.3 | 135 - 146.6 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 813 | 713.6 - 917.5 | 711.3 - 914.6 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 813.7 | 718.8 - 924.1 | 712 - 915.4 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WBTC / USDT** - price above upper edge (4.937e+04 vs 4.481e+04-4.916e+04); outlook flipped bearish
- **USDC / USDT** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
