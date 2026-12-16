# StarPool monitor run

- Run at: 2026-12-16T15:03:53+00:00
- Positions checked: 20
- NEW POSITION: 2
- RE-RANGE: 16
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 4
  - deferred: NVDAc / WETH, NVDAc / USDC, ANTc / USDC, cbZEC / USDC
- Pools that failed: 2
  - cbBTC / USDC: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))
  - WETH / USDC: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / USDC | Base | RE-RANGE | 4.34e+04 | 4.136e+04 - 4.683e+04 | 4.055e+04 - 4.624e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 1.001 | 0.9731 - 1.021 | 0.9706 - 1.032 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.338e+04 | 4.213e+04 - 4.613e+04 | 4.128e+04 - 4.548e+04 | 832 |
| WETH / USDC | Ethereum | RE-RANGE | 1,338 | 1,305 - 1,444 | 1,264 - 1,411 | - |
| LINK / WETH | Ethereum | RE-RANGE | 6.882 | 6.596 - 7.236 | 6.539 - 7.225 | 833 |
| WETH / DAI | Ethereum | RE-RANGE | 1,339 | 1,315 - 1,433 | 1,275 - 1,403 | 834 |
| WBTC / WETH | Ethereum | IN RANGE | 4.346e+04 | 4.248e+04 - 4.657e+04 | 4.119e+04 - 4.573e+04 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.334e+04 | 4.199e+04 - 4.637e+04 | 4.106e+04 - 4.562e+04 | 835 |
| WETH / USDC | Ethereum | RE-RANGE | 1,339 | 1,302 - 1,447 | 1,261 - 1,416 | 836 |
| WETH / USDT | Ethereum | RE-RANGE | 1,340 | 1,304 - 1,442 | 1,265 - 1,414 | 837 |
| cbBTC / WETH | Base | RE-RANGE | 4.366e+04 | 4.13e+04 - 4.628e+04 | 4.102e+04 - 4.629e+04 | 838 |
| AAVE / WETH | Ethereum | RE-RANGE | 84.57 | 81.5 - 89.45 | 80.44 - 88.69 | 839 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.347e+04 | 4.142e+04 - 4.662e+04 | 4.076e+04 - 4.618e+04 | 840 |
| WETH / USDC | Ethereum | RE-RANGE | 1,337 | 1,298 - 1,452 | 1,255 - 1,420 | 841 |
| FLUID / WETH | Ethereum | NEW POSITION | 0.9485 | - | 0.83 - 1.067 | 842 |
| KCS / WETH | Ethereum | NEW POSITION | 2.754 | - | 2.41 - 3.098 | 843 |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 122.1 | 116.3 - 127.3 | 116.3 - 128 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 121.7 | 113.6 - 128 | 114 - 129.3 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 132.8 | 119.8 - 147 | 118.9 - 146.6 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 601.9 | 562.2 - 682.1 | 538.4 - 665.4 | - |

## Why each action fired

- **cbBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **LINK / WETH** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
