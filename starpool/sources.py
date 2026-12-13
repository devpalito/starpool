"""Live data sources: DeFiLlama yields + GeckoTerminal, with an on-disk cache.

GeckoTerminal's free tier is ~30 req/min, so every call goes through a
process-wide throttle and a TTL cache.  Cache entries also make a cron run
cheap and reproducible if the API hiccups.
"""
from __future__ import annotations

import hashlib
import json
import time
from typing import Any

import requests

from .config import CACHE_DIR, CACHE_DIR as _CD  # noqa: F401

UA = {"User-Agent": "StarPool/1.0 (+https://github.com/devpalito/starpool)"}
DEFILLAMA_POOLS = "https://yields.llama.fi/pools"
GECKO = "https://api.geckoterminal.com/api/v2"
DEFAULT_TTL = 600
MIN_GECKO_INTERVAL = 3.2  # seconds between calls (~19/min, free tier is 30/min)

_last_gecko_call = 0.0


class SourceError(RuntimeError):
    pass


def _cache_path(key: str):
    digest = hashlib.sha1(key.encode()).hexdigest()[:20]
    return CACHE_DIR / f"{digest}.json"


def cached_get(url: str, params: dict | None = None, ttl: int = DEFAULT_TTL,
               soft_404: bool = False) -> Any:
    """GET json with a TTL disk cache. Raises SourceError on failure.

    soft_404 -> return None instead of raising when the resource does not exist.
    """
    from urllib.parse import urlencode

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    key = url + "?" + urlencode(sorted((params or {}).items()))
    path = _cache_path(key)
    if path.exists():
        try:
            blob = json.loads(path.read_text())
            if time.time() - blob.get("ts", 0) < ttl:
                return blob["body"]
        except (ValueError, OSError):
            pass

    last = None
    attempts = 5
    for attempt in range(attempts):
        try:
            resp = requests.get(url, params=params, headers=UA, timeout=30)
            if resp.status_code == 429:
                retry_after = resp.headers.get("Retry-After")
                try:
                    wait = float(retry_after) if retry_after else 20.0 * (attempt + 1)
                except ValueError:
                    wait = 20.0 * (attempt + 1)
                wait = min(max(wait, 15.0), 90.0)
                last = "HTTP 429 rate limited"
                if attempt < attempts - 1:
                    print(f"    . 429 from {url.split('/')[2]} - waiting {wait:.0f}s "
                          f"(attempt {attempt + 1}/{attempts})", flush=True)
                    time.sleep(wait)
                continue
            if resp.status_code != 200:
                last = f"HTTP {resp.status_code}: {resp.text[:160]}"
                if resp.status_code == 404 and soft_404:
                    path.write_text(json.dumps({"ts": time.time(), "body": None}))
                    return None
                if 400 <= resp.status_code < 500:
                    break
                time.sleep(1.5 * (attempt + 1))
                continue
            body = resp.json()
            path.write_text(json.dumps({"ts": time.time(), "body": body}))
            return body
        except (requests.RequestException, ValueError) as exc:  # network / json
            last = str(exc)[:200]
            time.sleep(1.5 * (attempt + 1))

    # Stale-if-error: a fresh CI runner has no cache, but a previous run may have
    # committed one. Serving slightly old candles beats dropping the pool.
    if path.exists():
        try:
            blob = json.loads(path.read_text())
            if blob.get("body") is not None:
                age = (time.time() - blob.get("ts", 0)) / 60.0
                print(f"    ! {url.split('/')[2]}: serving cached data ({age:.0f} min old) "
                      f"after {last}", flush=True)
                return blob["body"]
        except (ValueError, OSError):
            pass
    raise SourceError(f"GET {url} failed: {last}")


def _gecko(path: str, params: dict | None = None, ttl: int = DEFAULT_TTL,
           soft_404: bool = False) -> Any:
    """GeckoTerminal call with a global throttle."""
    global _last_gecko_call
    wait = MIN_GECKO_INTERVAL - (time.time() - _last_gecko_call)
    if wait > 0:
        time.sleep(wait)
    try:
        return cached_get(GECKO + path, params, ttl=ttl, soft_404=soft_404)
    finally:
        _last_gecko_call = time.time()


# ---------------------------------------------------------------- DeFiLlama
def fetch_llama_pools(ttl: int = 600) -> list[dict]:
    body = cached_get(DEFILLAMA_POOLS, ttl=ttl)
    data = body.get("data") if isinstance(body, dict) else None
    if not isinstance(data, list):
        raise SourceError("unexpected DeFiLlama payload")
    return data


# ---------------------------------------------------------------- GeckoTerminal
def gecko_pool(network: str, address: str) -> dict | None:
    """Pool metadata (name, base/quote tokens, price, reserves).

    Returns None only when GeckoTerminal answers 404; transient failures raise
    SourceError so callers can keep the pool marked UNVERIFIED instead of
    silently dropping it.
    """
    body = _gecko(f"/networks/{network}/pools/{address.lower()}", soft_404=True)
    data = body.get("data") if isinstance(body, dict) else None
    if not data:
        return None
    attrs = data.get("attributes") or {}
    base = ((data.get("relationships") or {}).get("base_token") or {}).get("data") or {}
    quote = ((data.get("relationships") or {}).get("quote_token") or {}).get("data") or {}
    attrs["_base_token_id"] = str(base.get("id", ""))
    attrs["_quote_token_id"] = str(quote.get("id", ""))
    return attrs


def gecko_ohlcv(network: str, address: str, aggregate: int = 4,
                limit: int = 120, token: str = "base") -> list[list[float]]:
    """4h candles, oldest-first: [ts, open, high, low, close, volume].

    `token` selects which leg is priced in USD: 'base' or 'quote'.
    """
    body = _gecko(
        f"/networks/{network}/pools/{address.lower()}/ohlcv/hour",
        {"aggregate": aggregate, "limit": limit, "token": token},
        ttl=300,
    )
    try:
        rows = body["data"]["attributes"]["ohlcv_list"]
    except (KeyError, TypeError):
        raise SourceError(f"no ohlcv for {network}:{address}")
    candles = []
    for row in rows:
        if len(row) < 5:
            continue
        ts, o, h, l, c = (float(row[0]), float(row[1]), float(row[2]),
                          float(row[3]), float(row[4]))
        vol = float(row[5]) if len(row) > 5 else 0.0
        if min(o, h, l, c) <= 0:
            continue
        candles.append([int(ts), o, h, l, c, vol])
    candles.sort(key=lambda r: r[0])
    return candles


def gecko_search_pools(query: str, page: int = 1, ttl: int = 1800) -> list[dict]:
    try:
        body = _gecko("/search/pools", {"query": query, "page": page}, ttl=ttl)
    except SourceError:
        return []
    return body.get("data") or []
