# StarPool monitor run

- Run at: 2026-12-22T20:56:06+00:00
- Positions checked: 20
- NEW POSITION: 0
- RE-RANGE: 17
- IN RANGE (silent): 3
- Suppressed by 2h dedupe: 0
- Alerts sent: 12
- Alerts deferred by cap (12): 5
  - deferred: WETH / USDT, NVDAc / WETH, ANTc / USDC, NVDAc / USDC, cbZEC / USDC

| Pool | Chain | Action | Price | Old range | New range | Message id |
|------|-------|--------|-------|-----------|-----------|------------|
| cbBTC / WETH | Base | RE-RANGE | 4.672e+04 | 4.305e+04 - 4.772e+04 | 4.437e+04 - 4.908e+04 | 1699 |
| cbBTC / USDC | Base | RE-RANGE | 4.661e+04 | 4.319e+04 - 4.749e+04 | 4.441e+04 - 4.88e+04 | 1700 |
| LINK / WETH | Ethereum | IN RANGE | 7.577 | 7.343 - 7.904 | 7.296 - 7.858 | - |
| WETH / USDT | Ethereum | RE-RANGE | 1,516 | 1,423 - 1,546 | 1,443 - 1,588 | 1701 |
| WETH / USDC | Ethereum | IN RANGE | 1,512 | 1,413 - 1,540 | 1,436 - 1,588 | - |
| USDC / USDT | Ethereum | IN RANGE | 0.9948 | 0.9731 - 1.021 | 0.967 - 1.023 | - |
| WETH / USDC | Ethereum | RE-RANGE | 1,514 | 1,399 - 1,543 | 1,442 - 1,586 | 1702 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.659e+04 | 4.36e+04 - 4.688e+04 | 4.48e+04 - 4.839e+04 | 1703 |
| AAVE / WETH | Ethereum | RE-RANGE | 91.44 | 85.73 - 93.57 | 87.56 - 95.33 | 1704 |
| cbBTC / WETH | Base | RE-RANGE | 4.658e+04 | 4.379e+04 - 4.772e+04 | 4.457e+04 - 4.858e+04 | 1705 |
| WETH / DAI | Ethereum | RE-RANGE | 1,515 | 1,411 - 1,536 | 1,451 - 1,578 | 1706 |
| WETH / USDC | Ethereum | RE-RANGE | 1,511 | 1,399 - 1,540 | 1,440 - 1,582 | 1707 |
| WBTC / USDT | Ethereum | RE-RANGE | 4.68e+04 | 4.373e+04 - 4.723e+04 | 4.494e+04 - 4.867e+04 | 1708 |
| WBTC / WETH | Ethereum | RE-RANGE | 4.659e+04 | 4.321e+04 - 4.748e+04 | 4.44e+04 - 4.878e+04 | 1709 |
| WBTC / USDC | Ethereum | RE-RANGE | 4.67e+04 | 4.344e+04 - 4.715e+04 | 4.476e+04 - 4.865e+04 | 1710 |
| WETH / USDT | Ethereum | RE-RANGE (deferred) | 1,514 | 1,400 - 1,540 | 1,443 - 1,584 | - |
| NVDAc / WETH | Base | RE-RANGE (deferred) | 135 | 129 - 142.6 | 128.3 - 141.6 | - |
| ANTc / USDC | Base | RE-RANGE (deferred) | 138.1 | 122.6 - 153 | 122.2 - 153.9 | - |
| NVDAc / USDC | Base | RE-RANGE (deferred) | 134.6 | 127.6 - 143 | 126.7 - 142.5 | - |
| cbZEC / USDC | Base | RE-RANGE (deferred) | 728.5 | 561 - 662.7 | 661.1 - 795.9 | - |

## Why each action fired

- **cbBTC / WETH** - outlook flipped bearish
- **cbBTC / USDC** - outlook flipped bearish
- **WETH / USDT** - outlook flipped bearish
- **WETH / USDC** - price within 20% of width of upper edge (1.88%); outlook flipped bearish
- **WBTC / WETH** - price within 20% of width of upper edge (0.62%)
- **AAVE / WETH** - outlook flipped bearish
- **cbBTC / WETH** - outlook flipped bearish
- **WETH / DAI** - price within 20% of width of upper edge (1.45%); outlook flipped bearish
- **WETH / USDC** - outlook flipped bearish
- **WBTC / USDT** - price within 20% of width of upper edge (0.92%); outlook flipped bearish
- **WBTC / WETH** - outlook flipped bearish
- **WBTC / USDC** - price within 20% of width of upper edge (0.96%); outlook flipped bearish
- **WETH / USDT** - price within 20% of width of upper edge (1.73%); outlook flipped bearish
- **NVDAc / WETH** - outlook flipped bearish
- **cbZEC / USDC** - price above upper edge (728.5 vs 561-662.7)

---

_Recommendation only - move liquidity manually. Impermanent loss can be reduced, not eliminated._
