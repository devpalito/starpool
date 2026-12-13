"""Telegram delivery: caption template + sendPhoto / sendMessage / sendDocument."""
from __future__ import annotations

import html
import json
import os
import time
from pathlib import Path
from typing import Any

import requests

from . import config as C


class TelegramError(RuntimeError):
    pass


class TelegramRateLimited(TelegramError):
    """Telegram answered HTTP 429; carries the retry_after hint in seconds."""

    def __init__(self, message: str, retry_after: float = 0.0):
        super().__init__(message)
        self.retry_after = float(retry_after or 0.0)


def _env(name: str) -> str | None:
    value = os.environ.get(name)
    return value.strip() if value and value.strip() else None


def token() -> str | None:
    return _env("TELEGRAM_BOT_TOKEN")


def chat_id() -> str | None:
    return _env("TELEGRAM_CHAT_ID")


def configured() -> bool:
    return bool(token() and chat_id())


# ---------------------------------------------------------------- formatting
def fmt_price(value: float) -> str:
    if value >= 1000:
        return f"{value:,.2f}"
    if value >= 1:
        return f"{value:,.4f}"
    return f"{value:,.6f}"


def fmt_usd(value: float) -> str:
    return f"${value:,.0f}"


def fmt_pct(value: float, digits: int = 2, signed: bool = False) -> str:
    return f"{value:+.{digits}f}%" if signed else f"{value:.{digits}f}%"


def outlook_label(pos: dict) -> str:
    klass = pos.get("outlook_class") or "Unknown"
    klass = str(klass).replace("_", " ").strip()
    prob = pos.get("outlook_prob")
    if prob is None:
        return html.escape(klass)
    return f"{html.escape(klass)} {prob:.0f}%"


def verify_label(pos: dict) -> str:
    v = (pos.get("verification") or {})
    status = v.get("status", "UNVERIFIED")
    if status == "VERIFIED":
        return "verified on-chain"
    if status == "MISMATCH":
        return "MISMATCH - possible fake pool"
    return "UNVERIFIED"


def build_caption(pos: dict, action: str, reasons: list[str] | None = None,
                  previous: dict | None = None) -> str:
    """Caption in the exact template structure the brief specifies (<=1024 chars)."""
    reasons = reasons or []
    lines = [action]
    lines.append(f"{pos['display']} {pos['fee_label']} | "
                 f"{pos['chain']} {pos['project']} | {pos['category']}")
    lines.append(f"Price: {fmt_price(pos['price'])} "
                 f"(24h {fmt_pct(pos['change_24h_pct'])})")
    width_half = (pos["upper"] - pos["lower"]) / pos["price"] * 100 / 2
    lines.append(f"Range: {fmt_price(pos['lower'])} - {fmt_price(pos['upper'])} "
                 f"(+/-{width_half:.2f}%)")
    lines.append(f"4h ATR: {pos['atr_pct_4h']:.2f}% | "
                 f"Position in range: {pos['position_in_range']:.0f}%")
    lines.append(f"DefiLlama APY: {pos['apy']:.2f}% | 30d avg: {pos['apy_mean30d']:.1f}% "
                 f"| Outlook: {outlook_label(pos)}")
    lines.append(f"Pool score: {pos['score']}/100 | Width x{pos['width_multiplier']} "
                 f"(APY sigma {pos['apy_sigma']})")
    lines.append(f"TVL: {fmt_usd(pos['tvl'])} | 24h vol: {fmt_usd(pos['volume_24h'])} "
                 f"| Est. fee APR: {pos['fee_apr']:.2f}%")
    lines.append(f"Contract: <code>{pos['address']}</code> ({verify_label(pos)})")

    if previous:
        lines.append(f"Prev range: {fmt_price(previous['lower'])} - "
                     f"{fmt_price(previous['upper'])}")
    if reasons:
        reason_text = "; ".join(reasons)
        if len(reason_text) > 220:
            reason_text = reason_text[:217] + "..."
        lines.append(f"Why: {html.escape(reason_text)}")

    lines.append(f'<a href="{html.escape(pos["url"])}">Open pool</a>')
    lines.append(C.DISCLAIMER)

    caption = "\n".join(lines)
    if len(caption) > C.CAPTION_LIMIT:
        # drop the optional why/prev lines before touching the core template
        trimmed = [ln for ln in lines if not ln.startswith("Why:")]
        caption = "\n".join(trimmed)
    if len(caption) > C.CAPTION_LIMIT:
        caption = caption[: C.CAPTION_LIMIT - 4] + "..."
    return caption


# ---------------------------------------------------------------- transport
_last_send_ts = 0.0


def reset_throttle() -> None:
    """Test/CLI hook: forget the last send time."""
    global _last_send_ts
    _last_send_ts = 0.0


def _throttle() -> None:
    """Space sends at least MIN_SEND_INTERVAL seconds apart (proactive limit)."""
    global _last_send_ts
    interval = C.MIN_SEND_INTERVAL
    if interval <= 0:
        return
    now = time.monotonic()
    wait = _last_send_ts + interval - now
    if wait > 0:
        time.sleep(wait)
    _last_send_ts = time.monotonic()


def _call(method: str, data: dict, files: dict | None = None) -> dict:
    tok = token()
    if not tok:
        raise TelegramError("TELEGRAM_BOT_TOKEN is not set")
    url = f"{C.TELEGRAM_API}/bot{tok}/{method}"
    try:
        if files:
            resp = requests.post(url, data=data, files=files, timeout=60)
        else:
            resp = requests.post(url, data=data, timeout=45)
    except requests.RequestException as exc:
        raise TelegramError(f"{method} transport error: {exc}") from exc
    try:
        body = resp.json()
    except ValueError:
        raise TelegramError(f"{method} returned non-JSON (HTTP {resp.status_code})")
    if not body.get("ok"):
        desc = body.get("description", "unknown error")
        params = body.get("parameters") or {}
        retry_after = params.get("retry_after")
        if resp.status_code == 429 or body.get("error_code") == 429:
            raise TelegramRateLimited(
                f"{method} rate limited: {desc} (HTTP 429, retry_after={retry_after})",
                retry_after if retry_after is not None else C.DEFAULT_RETRY_AFTER)
        raise TelegramError(f"{method} failed: {desc} (HTTP {resp.status_code})")
    return body["result"]


def _send_with_retry(method: str, make_call, *, attempts: int | None = None) -> dict:
    """Throttle, then call; on a 429 honour retry_after and retry (bounded)."""
    attempts = attempts or C.SEND_MAX_ATTEMPTS
    last: TelegramRateLimited | None = None
    for attempt in range(1, attempts + 1):
        _throttle()
        try:
            return make_call()
        except TelegramRateLimited as exc:
            last = exc
            if attempt >= attempts:
                raise
            wait = exc.retry_after or C.DEFAULT_RETRY_AFTER
            wait = max(0.0, min(float(wait), C.MAX_RETRY_AFTER))
            time.sleep(wait + 0.5)
    # unreachable, but keeps type checkers happy
    raise last if last else TelegramError(f"{method} failed")


def send_photo(path: Path, caption: str, target: str | None = None) -> dict:
    def _attempt() -> dict:
        with open(path, "rb") as fh:
            return _call("sendPhoto", {
                "chat_id": target or chat_id(),
                "caption": caption,
                "parse_mode": "HTML",
            }, files={"photo": (Path(path).name, fh, "image/png")})
    return _send_with_retry("sendPhoto", _attempt)


def send_message(text: str, target: str | None = None) -> dict:
    return _send_with_retry("sendMessage", lambda: _call("sendMessage", {
        "chat_id": target or chat_id(),
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": "true",
    }))


def send_document(path: Path, caption: str = "", target: str | None = None) -> dict:
    def _attempt() -> dict:
        with open(path, "rb") as fh:
            return _call("sendDocument", {
                "chat_id": target or chat_id(),
                "caption": caption[:C.CAPTION_LIMIT],
                "parse_mode": "HTML",
            }, files={"document": (Path(path).name, fh, "text/markdown")})
    return _send_with_retry("sendDocument", _attempt)


# ---------------------------------------------------------------- audit trail
def save_caption(name: str, caption: str, extra: dict | None = None) -> Path:
    """Persist the exact caption text that was sent, for the audit folder."""
    from datetime import datetime, timezone

    out = C.OUT_DIR / "captions"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{name}.txt"
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    body = [f"# sent {stamp} UTC", f"# chars {len(caption)}", "", caption]
    if extra:
        body += ["", "--- metadata ---", json.dumps(extra, indent=1)]
    path.write_text("\n".join(body))
    return path


def result_message_id(result: dict) -> int | None:
    return (result or {}).get("message_id")
