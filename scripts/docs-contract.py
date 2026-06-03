#!/usr/bin/env python3
"""Create or version an inter-team API contract.

Usage:
  docs-contract.py new <provider> <api> [--root PATH] [--consumers a,b]
  docs-contract.py bump <contract-path> [--breaking] [--deadline DATE]

Uses the flat single-file convention (version + version-history inside the file),
matching examples/nova-superapp/contracts/. A breaking bump raises the major
version and prints the consumer-notification checklist.
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _docs_lib import parse_frontmatter  # noqa: E402

SKELETON = """---
id: CONTRACT-{provider}-{api}
title: "{Provider} {Api} API"
version: 1.0.0
status: draft
provider: {provider}
consumers: [{consumers}]
owner: "@team-{provider}"
created: "{today}"
updated: "{today}"
traceability:
  upstream: []
---

# Contract — {Provider} {Api} API (v1)

> Single source of truth. Provider and consumer docs MUST point here, not re-describe fields.

## Endpoint

`POST /{api}`

## Request — fields

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `id`  | string | ✅ | ... |

## Response — success (200)

```json
{{ "status": "ok" }}
```

## Response — errors

| Code | When | Consumer must |
|------|------|---------------|
| `400` | invalid request | show error, do not swallow |

## Migration

n/a (v1).

## Version history

| Version | Date | Change | Type |
|---------|------|--------|------|
| 1.0.0 | {today} | Initial contract. | — |
"""


def today():
    return os.environ.get("DOCS_DATE") or datetime.date.today().isoformat()


def cmd_new(argv):
    pos = [a for a in argv if not a.startswith("--")]
    if len(pos) < 2:
        print("usage: docs-contract new <provider> <api> [--root PATH] [--consumers a,b]", file=sys.stderr)
        return 2
    provider, api = pos[0], pos[1]
    root = argv[argv.index("--root") + 1] if "--root" in argv else "."
    consumers = argv[argv.index("--consumers") + 1] if "--consumers" in argv else ""
    cdir = os.path.join(root, "contracts")
    os.makedirs(cdir, exist_ok=True)
    out = os.path.join(cdir, f"{provider}-{api}.contract.md")
    if os.path.exists(out):
        print(f"refusing to overwrite {out}", file=sys.stderr)
        return 1
    text = SKELETON.format(provider=provider, api=api, Provider=provider.capitalize(),
                           Api=api.capitalize(), consumers=consumers, today=today())
    open(out, "w", encoding="utf-8").write(text)
    print(f"==> created {os.path.relpath(out, root)} (v1.0.0, status draft)")
    return 0


def cmd_bump(argv):
    pos = [a for a in argv if not a.startswith("--")]
    if not pos:
        print("usage: docs-contract bump <contract-path> [--breaking] [--deadline DATE]", file=sys.stderr)
        return 2
    path = pos[0]
    breaking = "--breaking" in argv
    deadline = argv[argv.index("--deadline") + 1] if "--deadline" in argv else None
    if not os.path.exists(path):
        print(f"not found: {path}", file=sys.stderr)
        return 2
    text = open(path, encoding="utf-8").read()
    fm = parse_frontmatter(text)
    ver = str(fm.get("version", "1.0.0"))
    parts = (ver.split(".") + ["0", "0", "0"])[:3]
    major, minor, _patch = (int(p) for p in parts)
    if breaking:
        major, minor = major + 1, 0
    else:
        minor += 1
    newver = f"{major}.{minor}.0"

    new = re.sub(r"(?m)^version:.*$", f"version: {newver}", text, count=1)
    if re.search(r"(?m)^updated:", new):
        new = re.sub(r"(?m)^updated:.*$", f'updated: "{today()}"', new, count=1)
    kind = "**Breaking**" if breaking else "Non-breaking"
    row = f"| {newver} | {today()} | (describe change) | {kind} |"
    new = re.sub(r"(?m)^(\| 1\.0\.0 .*$)", r"\1\n" + row.replace("\\", r"\\"), new, count=1) \
        if "| 1.0.0 " in new else new + f"\n{row}\n"
    open(path, "w", encoding="utf-8").write(new)

    print(f"==> {os.path.basename(path)}: version {ver} -> {newver} ({'breaking' if breaking else 'minor'})")
    if breaking:
        consumers = fm.get("consumers")
        print("==> BREAKING — consumer-notification checklist:")
        print(f"    consumers to migrate: {consumers if consumers else '(fill consumers in frontmatter)'}")
        print(f"    migration deadline:   {deadline or '(set with --deadline DATE)'}")
        print("    mark the old version deprecated + assign consumers as PR reviewers (CODEOWNERS).")
    return 0


def main(argv):
    if len(argv) < 2 or argv[1] not in ("new", "bump"):
        print("usage: docs-contract <new|bump> ...", file=sys.stderr)
        return 2
    return cmd_new(argv[2:]) if argv[1] == "new" else cmd_bump(argv[2:])


if __name__ == "__main__":
    sys.exit(main(sys.argv))
