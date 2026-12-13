# StarPool

Uniswap v3 LP **range advisory** for Ethereum + Base, with candlestick charts,
on-chain contract verification and Telegram alerts on a 2-hour cron.

It does not move your money. It watches the pools, tells you where to place a
range, and pings you when the range needs to change.

```
python3 -m starpool scan        # discover pools, build ranges, verify contracts
python3 -m starpool monitor     # check ranges, alert on Telegram (cron entry point)
python3 -m starpool report      # daily markdown + summary chart
python3 -m starpool verify      # on-chain verification report
python3 -m starpool send-test   # one real Telegram alert (photo + caption)
python3 -m starpool doctor      # environment / data-source checks
```

## What it does

1. **Pools** - reads DeFiLlama `yields.llama.fi/pools`, keeps `uniswap-v3` on
   Ethereum and Base, applies TVL/volume floors, drops outliers and absurd APYs,
   and ranks by fee collection, turnover, depth and APY stability. Wraps the
   result in an interleaved Ethereum/Base watchlist of 8-16 pools.
2. **Positions** - pulls 4h OHLCV from GeckoTerminal for each pool contract and
   builds a symmetric range around spot from ATR(14).
3. **Contracts** - derives the pool address with
   `Factory.getPool(token0, token1, fee)` on the canonical factory, then reads
   `token0()`, `token1()`, `fee()` and `factory()` straight off the pool contract.
   Anything that disagrees is marked `MISMATCH` and never alerted.
4. **Monitoring** - compares spot against the stored range every run and emits
   `NEW POSITION`, `RE-RANGE` (with the reason) or nothing at all.
5. **Delivery** - a candlestick PNG plus a caption to Telegram; state is committed
   back to the repo so the next cron run knows what changed.

## Formulas (all in `starpool/analytics.py`)

| Quantity | Formula |
|---|---|
| ATR(14), 4h | mean of true range over the last 14 completed 4h candles |
| Effective ATR | `ATR% x sqrt(12)` - the 4h ATR scaled to a 48h horizon |
| Range half-width | `1.2 x effective ATR% x (1 + 0.25 x APY sigma)`, clamped to 2%-25% total width |
| APY sigma | `abs(apy - apyMean30d) / max(apyMean30d, 1)`, clipped to [0,3] |
| Estimated fee APR | `fee_tier x (volume24h / TVL) x 365` |
| Pool score | 0-100, weights below |

**Fee APR is optimistic, by design.** It assumes you hold the pool-average share
of liquidity, that all volume happens inside your range and that 24h volume
repeats for a year. Concentrated ranges earn more when in range and **zero** when
out of it. Treat it as an upper bound for ranking, not a forecast.

**Pool score (0-100)**: fee APR 15 · TVL depth 15 (log scale, $1M→0, $200M→max) ·
volume/TVL turnover 15 · APY stability 15 · DeFiLlama outlook 15 · ATR penalty 15
(tight 4h candles are LP-friendly) · on-chain verification 10.

## Re-range rules

An alert fires when **any** of these is true:

* price is outside the stored range (**always alerts**, ignores dedupe);
* price is within 20% of the range width from an edge;
* 4h ATR% is more than 1.5x the ATR% recorded when the range was set;
* DeFiLlama's outlook flipped bearish (`predictedClass` Down/Falling with p ≥ 0.5).

Dedupe: at most one alert per pool per 2-hour bucket, except a breach which always
alerts. `IN RANGE` is silent - that is the point of a monitor you can leave alone.

## Charts

`files/charts/<chain>-<symbol>-<fee>.png`, 1400x800: manual green/red OHLC bars
for the last 5 days of 4h candles, shaded LP range with edge lines, spot line,
ATR/score/verification subtitle.

## Data sources

* **DeFiLlama** `https://yields.llama.fi/pools` - TVL, volume, APY, 30d mean,
  predictions, token addresses, fee tier (`poolMeta`).
* **GeckoTerminal v2** (keyless, ~30 req/min, throttled + cached) - 4h OHLCV and
  pool metadata for the derived contract address.
* **JSON-RPC** - Ethereum (`ethereum-rpc.publicnode.com`, `eth.drpc.org`,
  `1rpc.io/eth`, blastapi, llamarpc) and Base (`mainnet.base.org`,
  `base-rpc.publicnode.com`, `base.drpc.org`, `1rpc.io/base`), with fallbacks.

Factories (confirmed live: they return the known WETH/USDC pools):

| Chain | Factory |
|---|---|
| Ethereum | `0x1F98431c8aD98523631AE4a59f267346ea31F984` |
| Base | `0x33128a8fC17869897dcE68Ed026d694621f6FDfD` |

## Local setup

```bash
pip install -r requirements.txt
export TELEGRAM_BOT_TOKEN=...      # bot token
export TELEGRAM_CHAT_ID=...        # numeric chat id
python3 -m starpool doctor
python3 -m starpool scan
python3 -m starpool monitor
```

`TELEGRAM_CHAT_ID` is required for anything that sends. `scan`, `verify` and
`doctor` work without it. Charts land in `files/charts/` and sent captions are
archived verbatim in `files/captions/`.

## GitHub Actions (the always-on part)

| Workflow | Cron | What |
|---|---|---|
| `.github/workflows/monitor.yml` (repo root) | `5 */2 * * *` | scan + monitor + Telegram, commits `starpool/state/` and `starpool/reports/` back |
| `.github/workflows/daily.yml` (repo root) | `0 13 * * *` | daily report + summary chart to Telegram, commits `starpool/reports/` |

Repo secrets required (Settings → Secrets and variables → Actions):

1. `TELEGRAM_BOT_TOKEN`
2. `TELEGRAM_CHAT_ID`

Both workflows also support `workflow_dispatch`.

## Files

```
starpool/
  config.py    constants, chains, factories, thresholds, caption URLs
  sources.py   DeFiLlama + GeckoTerminal clients, throttle, TTL cache
  onchain.py   eth_call, getPool, pool token0/token1/fee verification
  analytics.py ATR, range construction, fee APR, score, action rules
  scan.py      pool selection, position building, scan report
  monitor.py   the loop: decide, chart, send, persist
  charts.py    candlestick + daily summary rendering
  report.py    daily markdown + summary chart + delivery
  verify.py    verification report
  telegram.py  caption template, sendPhoto/sendMessage/sendDocument
  state.py     positions.json, 2h dedupe buckets, alert history
tests/test_analytics.py   strategy maths + ABI encoding (no network)
```

## Limitations

* Estimated fee APR ignores gas, rebalancing cost, position size and slippage.
* Ranges are symmetric around spot; a directional view needs manual adjustment.
* GeckoTerminal's free tier rate-limits aggressively - a full scan takes minutes
  and is throttled; cached responses keep cron runs cheap.
* Tokenized-equity v3 pools on Ethereum/Base are small ($50k-$250k TVL) and often
  near-zero volume. They are reported for information, not recommended at size.
* DeFiLlama's `predictions` are a third-party signal, not a guarantee.

_Recommendation only - move liquidity manually. Impermanent loss can be reduced,
not eliminated._
