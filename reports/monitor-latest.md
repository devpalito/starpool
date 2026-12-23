# StarPool monitor run

- Run at: 2026-12-23T15:03:50+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: LINK / WETH, NVDAc / WETH, cbZEC / WETH, cbZEC / USDC, ANTc / USDC
- Pools that failed: 1
  - WETH / USDT: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,493 | 1,453 - 1,589 | 1,421 - 1,566 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.651e+04 | 4.475e+04 - 4.97e+04 | 4.387e+04 - 4.916e+04 | 1809 |
| cbBTC / USDC | Base | RE-RANGE | 4.65e+04 | 4.492e+04 - 4.949e+04 | 4.405e+04 - 4.895e+04 | 1810 |
| USDC / USDT | Ethereum | IN RANGE | 0.9974 | 0.9731 - 1.021 | 0.9718 - 1.023 | - |
| WBTC / USDT | Ethereum | RE-RANGE | 4.657e+04 | 4.537e+04 - 4.928e+04 | 4.447e+04 - 4.866e+04 | 1811 |
| WETH / USDC | Ethereum | RE-RANGE | 1,495 | 1,450 - 1,594 | 1,418 - 1,572 | 1812 |
| WETH / DAI | Ethereum | RE-RANGE | 1,494 | 1,462 - 1,582 | 1,430 - 1,559 | 1813 |
| WETH / USDT | Ethereum | RE-RANGE | 1,494 | 1,456 - 1,591 | 1,422 - 1,566 | 1814 |
| WBTC / WETH | Ethereum | IN RANGE | 4.64e+04 | 4.514e+04 - 4.939e+04 | 4.409e+04 - 4.87e+04 | - |
| WBTC / WETH | Ethereum | RE-RANGE | 4.644e+04 | 4.49e+04 - 4.952e+04 | 4.399e+04 - 4.89e+04 | 1815 |
| WETH / USDC | Ethereum | RE-RANGE | 1,493 | 1,450 - 1,592 | 1,418 - 1,569 | 1816 |
| WETH / USDC | Ethereum | RE-RANGE | 1,493 | 1,449 - 1,592 | 1,418 - 1,569 | 1817 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.657e+04 | 4.507e+04 - 4.939e+04 | 4.423e+04 - 4.89e+04 | 1818 |
| AAVE / WETH | Ethereum | RE-RANGE | 89.15 | 86.34 - 95.08 | 84.54 - 93.76 | 1819 |
| cbBTC / WETH | Base | RE-RANGE | 4.642e+04 | 4.506e+04 - 4.941e+04 | 4.416e+04 - 4.869e+04 | 1820 |
| LINK / WETH | Ethereum | RE-RANGE (deferred) | 7.565 | 7.391 - 8.058 | 7.217 - 7.913 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 135.2 | 129.4 - 142.1 | 128.6 - 141.9 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 684.1 | 641.6 - 824.9 | 598.6 - 769.6 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 699.9 | 639.9 - 822.7 | 612.4 - 787.4 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 146.7 | 126 - 156.7 | 130.5 - 162.9 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
