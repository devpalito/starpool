"""Contract verification report: is each pool the real Uniswap v3 pool?"""
from __future__ import annotations

import json
from datetime import datetime, timezone

from . import config as C, onchain, scan


def run(*, scan_result: dict | None = None, log=print) -> dict:
    result = scan_result
    if result is None:
        path = C.STATE_DIR / "last_scan.json"
        if path.exists():
            result = json.loads(path.read_text())
    if result is None:
        result = scan.select(log=log)

    pools = result["positions"] + (result.get("stocks") or [])
    rows = []
    for pos in pools:
        t0, t1 = sorted([t.lower() for t in
                         (pos["verification"]["token0"], pos["verification"]["token1"])])
        fresh = onchain.verify_pool(pos["chain"], t0, t1, pos["fee_tier"],
                                    pos["address"])
        rows.append({
            "pool": pos["display"],
            "fee": pos["fee_label"],
            "chain": pos["chain"],
            "address": pos["address"],
            "factory": fresh["factory"],
            "factory_getPool": fresh["checks"].get("factory_getPool"),
            "pool_token0": fresh["checks"].get("pool_token0"),
            "pool_token1": fresh["checks"].get("pool_token1"),
            "pool_fee": fresh["checks"].get("pool_fee"),
            "pool_factory": fresh["checks"].get("pool_factory"),
            "bytecode": fresh["checks"].get("bytecode"),
            "status": fresh["status"],
            "notes": fresh["notes"],
        })
        log(f"  {fresh['status']:<10} {pos['display']} {pos['fee_label']} "
            f"[{pos['chain']}] {pos['address']}")

    verified = sum(1 for r in rows if r["status"] == onchain.VERIFIED)
    mismatched = sum(1 for r in rows if r["status"] == onchain.MISMATCH)
    unverified = len(rows) - verified - mismatched

    ts = datetime.now(timezone.utc)
    payload = {
        "generated_at": ts.isoformat(timespec="seconds"),
        "summary": {"verified": verified, "mismatch": mismatched,
                    "unverified": unverified, "total": len(rows)},
        "pools": rows,
    }
    C.STATE_DIR.mkdir(parents=True, exist_ok=True)
    (C.STATE_DIR / "verification.json").write_text(json.dumps(payload, indent=1))

    lines = [
        "# StarPool on-chain verification",
        "",
        f"Generated: {payload['generated_at']}  ",
        f"Factories: Ethereum `{C.CHAINS['Ethereum']['factory']}`, "
        f"Base `{C.CHAINS['Base']['factory']}`",
        "",
        f"**{verified} verified, {mismatched} mismatch, {unverified} unverified "
        f"of {len(rows)} pools.**",
        "",
        "| Pool | Fee | Chain | Address | Factory getPool | token0/token1/fee match | Status |",
        "|------|-----|-------|---------|-----------------|--------------------------|--------|",
    ]
    for r in rows:
        match = "yes" if (r["pool_token0"] and r["pool_fee"] is not None
                          and r["status"] == onchain.VERIFIED) else "no"
        lines.append(
            f"| {r['pool']} | {r['fee']} | {r['chain']} | `{r['address']}` | "
            f"`{r['factory_getPool']}` | {match} | **{r['status']}** |")
    bad = [r for r in rows if r["status"] != onchain.VERIFIED]
    if bad:
        lines += ["", "## Problems", ""]
        for r in bad:
            lines.append(f"- **{r['pool']}** ({r['address']}): {'; '.join(r['notes'])}")
    lines += ["", "## What this proves", "",
              "`getPool` returns the canonical pool for the token pair and fee tier "
              "on the official factory. The pool contract is then queried directly: "
              "`token0()`, `token1()`, `fee()` and `factory()` must all agree with the "
              "pair we charted. A different factory answer means the address is not the "
              "real pool - the classic fake-pool signature.", ""]
    C.REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    path = C.REPORTS_DIR / f"verification-{ts.strftime('%Y-%m-%d')}.md"
    path.write_text("\n".join(lines))
    (C.REPORTS_DIR / "verification-latest.md").write_text("\n".join(lines))
    payload["report"] = str(path)
    return payload
