#!/usr/bin/env python3
"""Promote a doc along its lifecycle status.

Usage: docs-promote.py <artifact-path> [target-status] [--deadline DATE]
Valid forward path: draft -> review -> active -> deprecated (published == active).
Updates status + date in frontmatter and prints the transition.
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _docs_lib import parse_frontmatter  # noqa: E402

ORDER = ["draft", "review", "active", "deprecated"]
ALIAS = {"published": "active", "in-review": "review", "approved": "active"}


def rank(status):
    return ORDER.index(ALIAS.get(status, status)) if ALIAS.get(status, status) in ORDER else -1


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    deadline = argv[argv.index("--deadline") + 1] if "--deadline" in argv else None
    if not args:
        print("usage: docs-promote <artifact-path> [target-status] [--deadline DATE]", file=sys.stderr)
        return 2
    path = args[0]
    if not os.path.exists(path):
        print(f"not found: {path}", file=sys.stderr)
        return 2

    text = open(path, encoding="utf-8").read()
    fm = parse_frontmatter(text)
    cur = fm.get("status", "draft")
    target = args[1] if len(args) > 1 else (ORDER[min(rank(cur) + 1, len(ORDER) - 1)] if rank(cur) >= 0 else "review")
    target = ALIAS.get(target, target)

    # validate transition
    if rank(target) >= 0 and rank(cur) >= 0 and rank(target) < rank(cur):
        print(f"==> WARN: backward transition {cur} -> {target} (use a note in the PR)")
    if target == "active":
        tr = fm.get("traceability") or {}
        has_test = any("TEST-" in t for t in tr.get("downstream", []))
        if "FR-" in fm.get("id", "") and not has_test:
            print("==> WARN: promoting to active without a downstream Test (unverified)")
    if target == "deprecated" and not deadline:
        print("==> WARN: deprecating without a migration deadline (--deadline DATE)")

    today = os.environ.get("DOCS_DATE") or datetime.date.today().isoformat()
    new = re.sub(r"(?m)^status:.*$", f"status: {target}", text, count=1)
    if re.search(r"(?m)^(date|updated):", new):
        new = re.sub(r"(?m)^(date|updated):.*$", lambda m: f'{m.group(1)}: "{today}"', new, count=1)
    open(path, "w", encoding="utf-8").write(new)

    print(f"==> {os.path.basename(path)}: status {cur} -> {target} (date {today})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
