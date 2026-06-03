#!/usr/bin/env python3
"""Report the four docs-health metrics.

Usage: docs-coverage.py [PATH]
  coverage      — % of docs with valid frontmatter (title+status)
  freshness     — count of active/published docs untouched > 180 days
  contribution  — distinct doc authors in the last 90 days (bus-factor signal)
  contract-sync — result of scripts/check-contracts.sh (if present)
"""
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _docs_lib import iter_doc_files, parse_frontmatter  # noqa: E402

FRESH_DAYS = 180


def git_epoch(path):
    try:
        out = subprocess.check_output(
            ["git", "log", "-1", "--format=%ct", "--", path],
            stderr=subprocess.DEVNULL, text=True).strip()
        return int(out) if out else 0
    except (subprocess.CalledProcessError, ValueError):
        return 0


def main(argv):
    root = argv[1] if len(argv) > 1 and not argv[1].startswith("-") else "."
    docs = list(iter_doc_files(root))
    total = len(docs)
    valid = stale = 0
    now = time.time()
    for path in docs:
        fm = parse_frontmatter(open(path, encoding="utf-8").read())
        if fm.get("title") and fm.get("status"):
            valid += 1
        ct = git_epoch(path)
        if fm.get("status") in ("active", "published") and ct and (now - ct) / 86400 > FRESH_DAYS:
            stale += 1

    # contribution: distinct authors touching docs in last 90 days
    try:
        out = subprocess.check_output(
            ["git", "log", "--since=90.days", "--format=%an", "--", root],
            stderr=subprocess.DEVNULL, text=True)
        authors = len({a for a in out.splitlines() if a.strip()})
    except subprocess.CalledProcessError:
        authors = 0

    # contract-sync
    cc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-contracts.sh")
    if os.path.exists(cc):
        rc = subprocess.run(["bash", cc], capture_output=True, text=True).returncode
        sync = "100% (pass)" if rc == 0 else "MISMATCH"
    else:
        sync = "n/a (no check-contracts.sh)"

    cov = f"{valid}/{total} ({100 * valid // total if total else 0}%)"
    metrics = [
        ("coverage", cov, "docs with valid frontmatter"),
        ("freshness", f"{stale} stale", f"active docs untouched > {FRESH_DAYS}d"),
        ("contribution", f"{authors} author(s)/90d", "bus-factor signal"),
        ("contract-sync", sync, "code matches contract"),
    ]
    print("==> Docs health\n")
    print("| Metric | Value | Means |")
    print("|--------|-------|-------|")
    for name, val, mean in metrics:
        print(f"| {name} | {val} | {mean} |")

    worst = []
    if total and valid < total:
        worst.append("coverage < 100%")
    if stale:
        worst.append("stale docs present")
    if authors <= 1:
        worst.append("bus-factor risk (<=1 author)")
    if sync == "MISMATCH":
        worst.append("contract out of sync")
    print("\n==> watch: " + (", ".join(worst) if worst else "nothing trending bad"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
