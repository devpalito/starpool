# StarPool monitor run

- Run at: 2026-12-24T07:10:32+00:00
- Positions checked: 16
- NEW POSITION: 0
- RE-RANGE: 10
- IN RANGE (silent): 6
- Suppressed by 2h dedupe: 0
- Alerts sent: 8
- Alerts deferred by cap (12): 0
- Pools that failed: 2
  - UNI / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))
  - AAVE / WETH: sendPhoto transport error: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| WETH / USDT | Ethereum | RE-RANGE | 1,540 | 1,460 - 1,602 | 1,466 - 1,614 | 1905 |
| WETH / USDC | Ethereum | IN RANGE | 1,541 | 1,449 - 1,592 | 1,465 - 1,617 | - |
| WBTC / WETH | Ethereum | IN RANGE | 4.762e+04 | 4.486e+04 - 4.962e+04 | 4.511e+04 - 5.013e+04 | - |
| USDC / USDT | Ethereum | IN RANGE | 1.002 | 0.9731 - 1.021 | 0.9762 - 1.028 | - |
| WETH / DAI | Ethereum | IN RANGE | 1,540 | 1,461 - 1,595 | 1,467 - 1,612 | - |
| cbBTC / WETH | Base | RE-RANGE | 4.763e+04 | 4.442e+04 - 4.993e+04 | 4.475e+04 - 5.05e+04 | 1906 |
| WETH / USDC | Ethereum | IN RANGE | 1,541 | 1,458 - 1,605 | 1,463 - 1,618 | - |
| cbBTC / USDC | Base | RE-RANGE | 4.766e+04 | 4.458e+04 - 4.983e+04 | 4.491e+04 - 5.04e+04 | 1907 |
| UNI / WETH | Ethereum | RE-RANGE | 4.427 | 4.132 - 4.622 | 4.174 - 4.68 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,539 | 1,457 - 1,603 | 1,462 - 1,616 | 1908 |
| WBTC / WETH | Ethereum | IN RANGE | 4.78e+04 | 4.514e+04 - 4.939e+04 | 4.551e+04 - 5.009e+04 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,539 | 1,462 - 1,600 | 1,465 - 1,612 | 1909 |
| AAVE / WETH | Ethereum | RE-RANGE | 92.13 | 86.69 - 96.41 | 87.15 - 97.11 | - |
| ants / USDC | Base | RE-RANGE | 0.4235 | 0.3803 - 0.4672 | 0.3788 - 0.4682 | 1910 |
| cbBTC / WETH | Base | RE-RANGE | 4.777e+04 | 4.466e+04 - 4.95e+04 | 4.53e+04 - 5.024e+04 | 1911 |
| USDm / USDC | Base | RE-RANGE | 1.002 | 0.9716 - 1.024 | 0.9759 - 1.029 | 1912 |

## Why each action fired

- **WETH / USDT** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **UNI / WETH** - outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **AAVE / WETH** - outlook flipped bearish
- **ants / USDC** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
