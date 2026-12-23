# StarPool monitor run

- Run at: 2026-12-23T09:04:55+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 19
- IN RANGE (silent): 1
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 6
  - deferred: WETH / USDC, UNI / WETH, NVDAc / WETH, cbZEC / WETH, cbZEC / USDC, ANTc / USDC
- Pools that failed: 1
  - cbBTC / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,519 | 1,450 - 1,600 | 1,451 - 1,588 | 1771 |
| cbBTC / WETH | Base | RE-RANGE | 4.725e+04 | 4.464e+04 - 4.986e+04 | 4.476e+04 - 4.973e+04 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.725e+04 | 4.483e+04 - 4.966e+04 | 4.493e+04 - 4.957e+04 | 1772 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.718e+04 | 4.516e+04 - 4.921e+04 | 4.525e+04 - 4.911e+04 | 1773 |
| USDC / USDT | Ethereum | IN RANGE | 0.9955 | 0.9731 - 1.021 | 0.9695 - 1.022 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,519 | 1,447 - 1,603 | 1,447 - 1,592 | 1774 |
| WETH / USDC | Ethereum | RE-RANGE | 1,520 | 1,448 - 1,600 | 1,449 - 1,591 | 1775 |
| WETH / USDT | Ethereum | RE-RANGE | 1,518 | 1,448 - 1,596 | 1,450 - 1,586 | 1776 |
| WETH / DAI | Ethereum | RE-RANGE | 1,519 | 1,457 - 1,591 | 1,457 - 1,581 | 1777 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.726e+04 | 4.488e+04 - 4.909e+04 | 4.514e+04 - 4.939e+04 | 1778 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.723e+04 | 4.479e+04 - 4.966e+04 | 4.491e+04 - 4.954e+04 | 1779 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.718e+04 | 4.499e+04 - 4.95e+04 | 4.502e+04 - 4.934e+04 | 1780 |
| cbBTC / WETH | Base | RE-RANGE | 4.73e+04 | 4.474e+04 - 4.925e+04 | 4.515e+04 - 4.946e+04 | 1781 |
| AAVE / WETH | Ethereum | RE-RANGE | 90.72 | 85.82 - 94.94 | 86.23 - 95.21 | 1782 |
| WETH / USDC | Ethereum | RE-RANGE (deferred) | 1,520 | 1,445 - 1,603 | 1,447 - 1,593 | - |
| UNI / WETH | Ethereum | RE-RANGE (deferred) | 4.23 | 3.996 - 4.484 | 3.992 - 4.468 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 135.5 | 126.2 - 140.2 | 128.6 - 142.4 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 702.8 | 615 - 790.7 | 615 - 790.7 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 716 | 611.2 - 785.8 | 626.5 - 805.5 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 140.2 | 123.6 - 154.5 | 125.5 - 154.9 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
