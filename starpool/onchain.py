"""On-chain verification of Uniswap v3 pools via public JSON-RPC."""
from __future__ import annotations

import time
from typing import Any

import requests

from .config import CHAINS

# function selectors
SEL_GET_POOL = "0x1698ee82"   # getPool(address,address,uint24)
SEL_TOKEN0 = "0x0dfe1681"     # token0()
SEL_TOKEN1 = "0xd21220a7"     # token1()
SEL_FEE = "0xddca3f43"        # fee()
SEL_FACTORY = "0xc45a0155"    # factory()

VERIFIED = "VERIFIED"
MISMATCH = "MISMATCH"
UNVERIFIED = "UNVERIFIED"


def _pad(addr: str) -> str:
    return addr.lower().replace("0x", "").rjust(64, "0")


def encode_get_pool(token_a: str, token_b: str, fee: int) -> str:
    return SEL_GET_POOL + _pad(token_a) + _pad(token_b) + format(fee, "064x")


def _rpc(chain: str, method: str, params: list) -> Any:
    """Try each RPC for the chain until one answers."""
    errors = []
    for url in CHAINS[chain]["rpcs"]:
        for attempt in range(2):
            try:
                resp = requests.post(
                    url,
                    json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
                    headers={"Content-Type": "application/json"},
                    timeout=20,
                )
                if resp.status_code != 200:
                    errors.append(f"{url} HTTP {resp.status_code}")
                    break
                body = resp.json()
                if "error" in body:
                    errors.append(f"{url} {body['error'].get('message')}")
                    break
                return body.get("result")
            except (requests.RequestException, ValueError) as exc:
                errors.append(f"{url} {type(exc).__name__}")
                time.sleep(0.8 * (attempt + 1))
    raise RuntimeError("; ".join(errors[:4]) or "no RPC")


def eth_call(chain: str, to: str, data: str) -> str | None:
    try:
        result = _rpc(chain, "eth_call", [{"to": to, "data": data}, "latest"])
    except RuntimeError:
        return None
    if not result or result in ("0x", "0x0") or len(result) < 66:
        return None
    return "0x" + result[-40:]


def eth_uint(chain: str, to: str, data: str) -> int | None:
    try:
        result = _rpc(chain, "eth_call", [{"to": to, "data": data}, "latest"])
    except RuntimeError:
        return None
    if not result or len(result) < 3:
        return None
    try:
        return int(result, 16)
    except ValueError:
        return None


def has_code(chain: str, address: str) -> bool | None:
    try:
        code = _rpc(chain, "eth_getCode", [address, "latest"])
    except RuntimeError:
        return None
    return bool(code and code not in ("0x", "0x0"))


def factory_pool(chain: str, token_a: str, token_b: str, fee: int) -> str | None:
    """Canonical pool address from the Uniswap v3 factory (token0<token1)."""
    t0, t1 = sorted([token_a.lower(), token_b.lower()])
    return eth_call(chain, CHAINS[chain]["factory"], encode_get_pool(t0, t1, fee))


def verify_pool(chain: str, token_a: str, token_b: str, fee: int,
                pool_address: str) -> dict:
    """Full on-chain check of a pool contract.

    Checks, in order:
      1. factory.getPool(token0, token1, fee) returns the same address;
      2. the pool contract holds bytecode;
      3. pool.token0()/token1()/fee() match the pair we think we are using.

    A factory that returns a *different* address is a hard MISMATCH - that is
    exactly the fake/duplicate-pool signal the brief asks for.
    """
    t0, t1 = sorted([token_a.lower(), token_b.lower()])
    out = {
        "chain": chain,
        "factory": CHAINS[chain]["factory"],
        "pool": pool_address.lower(),
        "token0": t0,
        "token1": t1,
        "fee": fee,
        "status": UNVERIFIED,
        "checks": {},
        "notes": [],
    }

    derived = factory_pool(chain, token_a, token_b, fee)
    out["checks"]["factory_getPool"] = derived
    if not derived:
        out["notes"].append("factory eth_call failed on all RPCs")
        return out

    if derived.lower() != pool_address.lower():
        out["status"] = MISMATCH
        out["notes"].append(
            f"factory returns {derived.lower()} but pool used for data is "
            f"{pool_address.lower()} - possible fake pool"
        )
        return out

    code = has_code(chain, pool_address)
    out["checks"]["bytecode"] = code
    if not code:
        out["notes"].append("no bytecode at address")
        return out

    on_token0 = eth_call(chain, pool_address, SEL_TOKEN0)
    on_token1 = eth_call(chain, pool_address, SEL_TOKEN1)
    on_fee = eth_uint(chain, pool_address, SEL_FEE)
    on_factory = eth_call(chain, pool_address, SEL_FACTORY)
    out["checks"].update({
        "pool_token0": on_token0,
        "pool_token1": on_token1,
        "pool_fee": on_fee,
        "pool_factory": on_factory,
    })

    mismatched = []
    if on_token0 and on_token0.lower() != t0:
        mismatched.append("token0")
    if on_token1 and on_token1.lower() != t1:
        mismatched.append("token1")
    if on_fee is not None and on_fee != fee:
        mismatched.append("fee")
    if on_factory and on_factory.lower() != CHAINS[chain]["factory"].lower():
        mismatched.append("factory")

    if mismatched:
        out["status"] = MISMATCH
        out["notes"].append("pool contract disagrees on: " + ", ".join(mismatched))
        return out

    if on_token0 and on_token1 and on_fee is not None:
        out["status"] = VERIFIED
        out["notes"].append("factory + pool storage + bytecode all agree")
    else:
        out["notes"].append("pool answered only partially (token/fee reads failed)")
    return out
