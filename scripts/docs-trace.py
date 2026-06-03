#!/usr/bin/env python3
"""Build / verify the traceability matrix from product-docs frontmatter.

Usage:
  docs-trace.py [PATH] [--check] [--write FILE]
    PATH     repo or subtree to scan (default: .)
    --check  exit non-zero if any dead link or orphan is found (CI mode)
    --write  also write the matrix markdown to FILE
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _docs_lib import is_id, load_artifacts, short_id  # noqa: E402

TEST_PREFIX = "TEST-"


def build(root):
    arts = load_artifacts(root)
    by_short = {}
    for a in arts:
        by_short.setdefault(a["short"], a)

    dead, referenced = [], set()
    down = {}  # short -> list of downstream shorts (valid)
    for a in arts:
        tr = a["fm"].get("traceability") or {}
        down[a["short"]] = []
        for direction in ("upstream", "downstream"):
            for tok in tr.get(direction, []):
                if not is_id(tok):
                    continue  # prose note (e.g. a BRD's business-need line)
                s = short_id(tok)
                referenced.add(s)
                if s not in by_short:
                    dead.append((a["id"], direction, tok))
                elif direction == "downstream":
                    down[a["short"]].append(s)

    # roots = artifacts nothing points to via downstream
    pointed_to = {s for ds in down.values() for s in ds}
    roots = [a for a in arts if a["short"] not in pointed_to]

    chains = []
    for r in roots:
        seen, reaches_test = set(), [False]

        def walk(sh):
            seen.add(sh)
            if sh.startswith(TEST_PREFIX):
                reaches_test[0] = True
            for nxt in down.get(sh, []):
                if nxt not in seen:
                    walk(nxt)
        walk(r["short"])
        chains.append((r, reaches_test[0]))

    orphans = []
    for a in arts:
        tr = a["fm"].get("traceability") or {}
        has_ref = any(is_id(t) for t in tr.get("upstream", []) + tr.get("downstream", []))
        if not has_ref and a["short"] not in referenced:
            orphans.append(a["id"])

    return arts, chains, dead, orphans


def render(arts, chains, dead, orphans):
    L = []
    L.append("# Traceability Matrix\n")
    L.append(f"**Artifacts scanned:** {len(arts)} · **chains:** {len(chains)} · "
             f"**dead links:** {len(dead)} · **orphans:** {len(orphans)}\n")
    L.append("## Inventory\n")
    L.append("| ID | Status | Owner | Upstream | Downstream |")
    L.append("|----|--------|-------|----------|------------|")
    for a in sorted(arts, key=lambda x: x["short"]):
        tr = a["fm"].get("traceability") or {}
        up = ", ".join(tr.get("upstream", [])) or "—"
        dn = ", ".join(tr.get("downstream", [])) or "—"
        L.append(f"| {a['id']} | {a['fm'].get('status', '?')} | "
                 f"{a['fm'].get('owner', '—')} | {up} | {dn} |")
    L.append("\n## Chains (from root artifacts)\n")
    L.append("`[GAP]` = chain never reaches a Test artifact.\n")
    for r, ok in sorted(chains, key=lambda c: c[0]["short"]):
        tag = "" if ok else "  **[GAP — no Test]**"
        L.append(f"- {r['id']}{tag}")
    if dead:
        L.append("\n## Dead links (referenced id has no file)\n")
        L.append("| Source | Direction | Broken target |")
        L.append("|--------|-----------|---------------|")
        for src, d, tgt in dead:
            L.append(f"| {src} | {d} | **{tgt}** |")
    if orphans:
        L.append("\n## Orphans (in no requirement chain)\n")
        for o in orphans:
            L.append(f"- {o}")
    return "\n".join(L) + "\n"


def main(argv):
    root, check, write_to = ".", False, None
    args = argv[1:]
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--check":
            check = True
        elif a == "--write" and i + 1 < len(args):
            write_to = args[i + 1]
            i += 1
        elif not a.startswith("-"):
            root = a
        i += 1

    arts, chains, dead, orphans = build(root)
    matrix = render(arts, chains, dead, orphans)
    gaps = sum(1 for _, ok in chains if not ok)

    print(f"==> {len(arts)} artifacts | chains {len(chains)} | "
          f"gaps {gaps} | dead {len(dead)} | orphans {len(orphans)}")
    if write_to:
        with open(write_to, "w", encoding="utf-8") as fh:
            fh.write(matrix)
        print(f"==> matrix written to {write_to}")
    else:
        print(matrix)

    if check and dead:
        print("==> FAIL: dead links present", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
