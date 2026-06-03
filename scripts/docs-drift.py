#!/usr/bin/env python3
"""Detect documentation drift.

Heuristics (all advisory unless --check):
  1. stale-vs-code  — a doc whose nearest sibling `src/` dir has newer commits.
  2. freshness      — an active/published doc untouched for > 180 days.
  3. contract-sync  — runs scripts/check-contracts.sh if present.

Usage: docs-drift.py [PATH] [--check]
"""
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _docs_lib import iter_doc_files, parse_frontmatter  # noqa: E402

STALE_CODE_DAYS = 14
FRESH_DAYS = 180
LIVE = {"active", "published"}


def git_epoch(path):
    try:
        out = subprocess.check_output(
            ["git", "log", "-1", "--format=%ct", "--", path],
            stderr=subprocess.DEVNULL, text=True).strip()
        return int(out) if out else 0
    except (subprocess.CalledProcessError, ValueError):
        return 0


def nearest_src(path):
    """Walk up from the doc looking for a sibling src/ directory."""
    d = os.path.dirname(path)
    for _ in range(6):
        cand = os.path.join(d, "src")
        if os.path.isdir(cand):
            return cand
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return None


def main(argv):
    root = "."
    check = False
    for a in argv[1:]:
        if a == "--check":
            check = True
        elif not a.startswith("-"):
            root = a

    now = time.time()
    findings = []  # (severity, path, reason, action)

    for path in iter_doc_files(root):
        rel = os.path.relpath(path, root)
        doc_ct = git_epoch(path)
        fm = parse_frontmatter(open(path, encoding="utf-8").read())

        src = nearest_src(path)
        if src and doc_ct:
            src_ct = git_epoch(src)
            if src_ct and src_ct - doc_ct > STALE_CODE_DAYS * 86400:
                findings.append(("HIGH", rel,
                                 f"code in {os.path.relpath(src, root)} is newer than this doc",
                                 "review the doc against the code change"))

        if fm.get("status") in LIVE and doc_ct:
            age_days = (now - doc_ct) / 86400
            if age_days > FRESH_DAYS:
                findings.append(("MED", rel,
                                 f"{int(age_days)}d since last update, status={fm['status']}",
                                 "freshness sweep: update or archive"))

    cc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-contracts.sh")
    contract_high = False
    if os.path.exists(cc):
        r = subprocess.run(["bash", cc], capture_output=True, text=True)
        status = "OK" if r.returncode == 0 else "MISMATCH"
        print(f"==> contract-sync (check-contracts.sh): {status}")
        if r.returncode != 0:
            contract_high = True
            sys.stdout.write(r.stdout)
    else:
        print("==> contract-sync: skipped (scripts/check-contracts.sh not found)")

    high = [f for f in findings if f[0] == "HIGH"] + ([("HIGH", "contracts", "code↔contract mismatch", "fix handler or contract")] if contract_high else [])
    print(f"==> Drift: {len(findings)} doc finding(s) | {len(high)} HIGH")
    for sev, rel, reason, action in sorted(findings, key=lambda f: f[0]):
        print(f"  [{sev}] {rel}\n        why: {reason}\n        do:  {action}")

    if check and high:
        print("==> FAIL: HIGH drift present", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
