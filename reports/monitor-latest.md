# StarPool monitor run

- Run at: 2026-12-23T07:12:29+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 19
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: LINK / WETH, WBTC / WETH, NVDAc / WETH, cbZEC / WETH, NVDAc / USDC, cbZEC / USDC
- Pools that failed: 1
  - WBTC / USDT: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / WETH | Base | RE-RANGE | 4.725e+04 | 4.472e+04 - 4.988e+04 | 4.464e+04 - 4.986e+04 | 1759 |
| WETH / USDT | Ethereum | RE-RANGE | 1,525 | 1,450 - 1,600 | 1,450 - 1,600 | 1760 |
| cbBTC / USDC | Base | RE-RANGE | 4.724e+04 | 4.48e+04 - 4.963e+04 | 4.483e+04 - 4.966e+04 | 1761 |
| WETH / USDC | Ethereum | RE-RANGE | 1,524 | 1,444 - 1,602 | 1,445 - 1,603 | 1762 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.718e+04 | 4.517e+04 - 4.921e+04 | 4.516e+04 - 4.921e+04 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,525 | 1,446 - 1,601 | 1,447 - 1,603 | 1763 |
| WETH / USDC | Ethereum | RE-RANGE | 1,524 | 1,446 - 1,599 | 1,448 - 1,600 | 1764 |
| USDC / USDT | Ethereum | IN RANGE | 0.9988 | 0.9731 - 1.021 | 0.9719 - 1.026 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,522 | 1,450 - 1,598 | 1,448 - 1,596 | 1765 |
| WETH / DAI | Ethereum | RE-RANGE | 1,524 | 1,455 - 1,593 | 1,457 - 1,591 | 1766 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.722e+04 | 4.474e+04 - 4.956e+04 | 4.479e+04 - 4.966e+04 | 1767 |
| cbBTC / WETH | Base | RE-RANGE | 4.699e+04 | 4.492e+04 - 4.943e+04 | 4.474e+04 - 4.925e+04 | 1768 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.724e+04 | 4.494e+04 - 4.944e+04 | 4.499e+04 - 4.95e+04 | 1769 |
| AAVE / WETH | Ethereum | RE-RANGE | 90.38 | 85.67 - 94.66 | 85.82 - 94.94 | 1770 |
| LINK / WETH | Ethereum | RE-RANGE (deferred) | 7.658 | 7.294 - 8.048 | 7.311 - 8.005 | - |
| WBTC / WETH | Ethereum | RE-RANGE (deferred) | 4.698e+04 | 4.488e+04 - 4.909e+04 | 4.488e+04 - 4.909e+04 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 133.2 | 126.1 - 140.1 | 126.2 - 140.2 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 702.8 | 624.7 - 803.2 | 615 - 790.7 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 134.9 | 124.9 - 141.2 | 126.6 - 143.1 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 698.5 | 661.1 - 795.9 | 611.2 - 785.8 | - |

## Why each action fired

- **cbBTC / WETH** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
