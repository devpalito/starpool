# StarPool monitor run

- Run at: 2026-12-23T11:00:46+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 18
- IN RANGE (silent): 2
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: LINK / WETH, NVDAc / WETH, cbZEC / WETH, cbZEC / USDC, ANTc / USDC
- Pools that failed: 1
  - AAVE / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,517 | 1,451 - 1,588 | 1,447 - 1,586 | 1783 |
| cbBTC / WETH | Base | RE-RANGE | 4.76e+04 | 4.476e+04 - 4.973e+04 | 4.503e+04 - 5.017e+04 | 1784 |
| cbBTC / USDC | Base | RE-RANGE | 4.757e+04 | 4.493e+04 - 4.957e+04 | 4.52e+04 - 4.994e+04 | 1785 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.73e+04 | 4.525e+04 - 4.911e+04 | 4.528e+04 - 4.932e+04 | 1786 |
| USDC / USDT | Ethereum | IN RANGE | 0.9965 | 0.9731 - 1.021 | 0.9701 - 1.023 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,517 | 1,447 - 1,592 | 1,444 - 1,591 | 1787 |
| WETH / USDC | Ethereum | RE-RANGE | 1,517 | 1,449 - 1,591 | 1,445 - 1,588 | 1788 |
| WETH / DAI | Ethereum | RE-RANGE | 1,519 | 1,457 - 1,581 | 1,457 - 1,580 | 1789 |
| WETH / USDT | Ethereum | RE-RANGE | 1,517 | 1,450 - 1,586 | 1,448 - 1,586 | 1790 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.724e+04 | 4.491e+04 - 4.954e+04 | 4.486e+04 - 4.962e+04 | 1791 |
| WBTC / WETH | Ethereum | IN RANGE | 4.725e+04 | 4.514e+04 - 4.939e+04 | 4.504e+04 - 4.946e+04 | - |
| WBTC / USDC | Ethereum | RE-RANGE | 4.73e+04 | 4.502e+04 - 4.934e+04 | 4.507e+04 - 4.953e+04 | 1792 |
| WETH / USDC | Ethereum | RE-RANGE | 1,517 | 1,447 - 1,593 | 1,443 - 1,590 | 1793 |
| AAVE / WETH | Ethereum | RE-RANGE | 90.72 | 86.23 - 95.21 | 86.14 - 95.29 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.724e+04 | 4.515e+04 - 4.946e+04 | 4.504e+04 - 4.943e+04 | 1794 |
| LINK / WETH | Ethereum | RE-RANGE (deferred) | 7.678 | 7.311 - 8.005 | 7.335 - 8.02 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 136.2 | 128.6 - 142.4 | 129.3 - 143.2 | - |
| cbZEC / WETH | Base | RE-RANGE (deferred) | 719.6 | 615 - 790.7 | 629.7 - 809.6 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 702.6 | 626.5 - 805.5 | 614.8 - 790.4 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 141.4 | 125.5 - 154.9 | 126 - 156.7 | - |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WBTC / USDT** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / DAI** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
