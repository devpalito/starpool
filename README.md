# starpool - Crypto LP Pool Analyst

An n8n agent that analyses concentrated-liquidity pools, recommends positions and price ranges, monitors them and alerts on Telegram.

Snapshot: 2026-12-13 (America/Denver)

## Scope
- DEXes: Uniswap v3 (Ethereum, Arbitrum, Base), PancakeSwap v3, Orca (Solana), Raydium (Solana)
- Tokenized stock pools (best available venue)
- Mode: recommend and alert only. No on-chain execution, no wallet keys.

## Components
- n8n agent `Crypto LP Pool Analyst` (agent id 7V3y4AVkZgTZPs1x) - see `agent/config-summary.md`
- n8n sub-workflow `LP Market Data Tool` (workflow id WmNHKX7q20tv6aEm) - `workflows/lp-market-data.workflow.ts`
- Telegram channel for all alerts and reports
- GitHub MCP server for pushing system snapshots

## Schedules (America/Denver)
| Task | Cron |
|---|---|
| 2-hour candlestick range check | `0 */2 * * *` |
| Daily pool re-evaluation and alerts | `0 7 * * *` |
| Daily report | `0 18 * * *` |

## Data sources
GeckoTerminal (pools, contract addresses, OHLCV candles) and DeFiLlama yields (TVL, fee APR, volume, IL). Candlestick charts are rendered with QuickChart.

## Legitimacy checks
Every recommended pool lists the pool and token contract addresses with explorer links and is labelled `verified` only if confirmed against an official source.

## Disclaimer
Analysis only, not financial advice. Data comes from public APIs and may be delayed.

No credentials or secrets are stored in this repository.
