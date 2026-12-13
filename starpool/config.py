"""Static configuration for StarPool.

Everything that is a magic number in the strategy lives here so the README and
the code cannot drift apart.
"""
from __future__ import annotations

import os
from pathlib import Path

# ---------------------------------------------------------------- paths
PKG_DIR = Path(__file__).resolve().parent
ROOT = PKG_DIR.parent                      # .../starpool
STATE_DIR = ROOT / "state"
STATE_FILE = STATE_DIR / "positions.json"
CACHE_DIR = STATE_DIR / "cache"
REPORTS_DIR = ROOT / "reports"
# user-facing artefacts (charts shown in chat / sent to Telegram)
OUT_DIR = Path(os.environ.get("STARPOOL_OUT_DIR", ROOT.parent / "files"))
CHART_DIR = OUT_DIR / "charts"

# ---------------------------------------------------------------- chains
# Uniswap v3 factory addresses, confirmed live against public RPCs:
#   Ethereum 1F98431c... -> getPool(USDC,WETH,500) = 0x88e6a0c2... (WETH/USDC 0.05%)
#   Base     33128a8f...  -> getPool(WETH,USDC,3000) = 0x6c561b44... (WETH/USDC 0.3%)
CHAINS = {
    "Ethereum": {
        "gecko": "eth",
        "chain_id": 1,
        "factory": "0x1F98431c8aD98523631AE4a59f267346ea31F984",
        "rpcs": [
            "https://ethereum-rpc.publicnode.com",
            "https://eth.drpc.org",
            "https://1rpc.io/eth",
            "https://eth-mainnet.public.blastapi.io",
            "https://eth.llamarpc.com",
        ],
        "explorer": "https://etherscan.io",
        "native": "ETH",
    },
    "Base": {
        "gecko": "base",
        "chain_id": 8453,
        "factory": "0x33128a8fC17869897dcE68Ed026d694621f6FDfD",
        "rpcs": [
            "https://mainnet.base.org",
            "https://base-rpc.publicnode.com",
            "https://base.drpc.org",
            "https://1rpc.io/base",
        ],
        "explorer": "https://basescan.org",
        "native": "ETH",
    },
}
SUPPORTED_CHAINS = tuple(CHAINS)

# ---------------------------------------------------------------- selection
MIN_TVL_USD = float(os.environ.get("STARPOOL_MIN_TVL", 2_000_000))
MIN_VOL_24H_USD = float(os.environ.get("STARPOOL_MIN_VOL24H", 250_000))
MAX_APY = 400.0                 # above this is farming noise / outlier
MIN_APY_PCT_30D = -95.0         # a 30d collapse is a red flag
TARGET_POSITIONS = (8, 16)      # inclusive bounds of the watchlist
STOCK_TVL_FLOOR = 50_000        # tokenized-equity pools are small by nature
# tokenized equities: Coinbase "c" tokens on Base (all 0xb2000... addresses),
# xStocks "x" / Backed "on" style symbols elsewhere
STOCK_PATTERN = r"(?:^|[-/ _])(TSLA|NVDA|SPY|AAPL|COIN|GOOGL|MSFT|AMZN|MSTR|QQQ)[CX]?(?:[-/ _]|$)"
STOCK_ADDRESS_PREFIX = "0xb2000"

# wrapped-native / wrapped-BTC style legs: never the interesting side to price
NATIVE_LIKE = {
    "WETH", "ETH", "WBTC", "CBBTC", "TBTC", "WSTETH", "STETH", "RETH", "CBETH",
    "WBNB", "WSOL", "WMATIC", "SFRXETH", "EZSOL", "WEETH",
}

# quote assets treated as USD for range pricing purposes
STABLES = {
    "USDC", "USDT", "DAI", "USDS", "USDE", "FRAX", "LUSD", "GHO", "PYUSD",
    "CRVUSD", "TUSD", "USDB", "SUSDE", "SUSDS", "USDP", "USDD", "USDBC",
    "USDC.E", "USD+", "DOLA", "MIM", "ALUSD",
}

# priority pairs get a scoring bonus so the watchlist is not all long-tail
PRIORITY_PAIRS = [
    ("WETH", "USDC"),
    ("WETH", "USDT"),
    ("CBBTC", "WETH"),
    ("USDC", "USDT"),
    ("WBTC", "WETH"),
]

# ---------------------------------------------------------------- engine
ATR_PERIOD = 14
ATR_MULT = 1.2                  # range half-width = ATR_MULT * ATR%
MIN_WIDTH_PCT = 0.02
MAX_WIDTH_PCT = 0.25
APY_SIGMA_WEIGHT = 0.25         # width *= (1 + 0.25 * sigma)
RANGE_EDGE_FRACTION = 0.20      # alert when inside 20% of the half-width from an edge
ATR_REGIME_SHIFT = 1.5          # 4h ATR% grew > 1.5x since the range was set
DEDUPE_BUCKET_SECONDS = 2 * 3600
CANDLE_LOOKBACK = 120           # 4h candles (~20 days); chart shows last CHART_CANDLES
CHART_CANDLES = 30              # 5 days of 4h candles

# ---------------------------------------------------------------- telegram
TELEGRAM_API = "https://api.telegram.org"
CAPTION_LIMIT = 1024

# Delivery safety: Telegram allows ~20 messages/minute per chat. Proactive
# throttle (seconds between sends) + a hard per-run cap so a cold start on an
# empty state can never burst the whole watchlist into the chat.
MIN_SEND_INTERVAL = float(os.environ.get("STARPOOL_MIN_SEND_INTERVAL", 3.5))
MAX_ALERTS_PER_RUN = int(os.environ.get("MAX_ALERTS_PER_RUN", 12))
SEND_MAX_ATTEMPTS = int(os.environ.get("STARPOOL_SEND_MAX_ATTEMPTS", 3))
DEFAULT_RETRY_AFTER = 5.0        # fallback when a 429 omits retry_after
MAX_RETRY_AFTER = 60.0           # never sleep longer than this on a 429
UNISWAP_POOL_URL = "https://app.uniswap.org/explore/pools/{network}/{address}"
GECKO_POOL_URL = "https://www.geckoterminal.com/{network}/pools/{address}"

WALLET = os.environ.get(
    "STARPOOL_WALLET", "0x5b82797F666D9aAc0b69025362eA80c1e7D3D6a7"
)
DISCLAIMER = (
    "Recommendation only - move liquidity manually. "
    "Impermanent loss can be reduced, not eliminated."
)


def fee_tier_from_meta(meta: str | None) -> int | None:
    """'0.05%' -> 500, '0.3%' -> 3000, '1%' -> 10000, '0.01%' -> 100."""
    if not meta:
        return None
    text = meta.strip().replace("%", "")
    try:
        pct = float(text)
    except ValueError:
        return None
    return int(round(pct * 10_000))


def fee_tier_label(fee: int) -> str:
    pct = fee / 10_000
    text = ("%.4f" % pct).rstrip("0").rstrip(".")
    return text + "%"
