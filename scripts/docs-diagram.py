#!/usr/bin/env python3
"""Render the traceability chains as a Mermaid flowchart from product-docs frontmatter.

Usage:
  docs-diagram.py [PATH] [--write FILE]
    PATH     repo or subtree to scan (default: .)
    --write  write the Mermaid markdown to FILE (default: print to stdout)

Reads each artifact's `traceability.upstream`/`downstream` and emits a `flowchart TD`
where every edge is parent --> child. Node label = artifact id (+ status). Standard
library only; reuses the kit's frontmatter parser.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _docs_lib import is_id, load_artifacts, short_id  # noqa: E402


def node_id(short):
    """Mermaid node ids must be token-safe — map FR-001 -> FR_001."""
    return re.sub(r"[^0-9A-Za-z]", "_", short)


def build(root):
    arts = load_artifacts(root)
    by_short = {a["short"]: a for a in arts}
    edges = set()  # (parent_short, child_short)

    for a in arts:
        tr = a["fm"].get("traceability") or {}
        for tok in tr.get("upstream", []) or []:
            if is_id(tok):
                edges.add((short_id(tok), a["short"]))
        for tok in tr.get("downstream", []) or []:
            if is_id(tok):
                edges.add((a["short"], short_id(tok)))

    lines = ["```mermaid", "flowchart TD"]
    # declare nodes (known artifacts get a status; referenced-but-missing get a ??? marker)
    seen = set()
    for short in sorted(by_short) + sorted(
        {s for e in edges for s in e if s not in by_short}
    ):
        if short in seen:
            continue
        seen.add(short)
        if short in by_short:
            status = by_short[short]["fm"].get("status", "?")
            lines.append(f'    {node_id(short)}["{short}<br/>({status})"]')
        else:
            lines.append(f'    {node_id(short)}["{short}<br/>(MISSING)"]:::missing')
    for parent, child in sorted(edges):
        lines.append(f"    {node_id(parent)} --> {node_id(child)}")
    lines.append("    classDef missing stroke:#c00,stroke-width:2px;")
    lines.append("```")
    return "\n".join(lines), len(by_short), len(edges)


def main(argv):
    root = "."
    write = None
    i = 0
    while i < len(argv):
        if argv[i] == "--write":
            write = argv[i + 1]
            i += 2
        else:
            root = argv[i]
            i += 1

    diagram, n_nodes, n_edges = build(root)
    if write:
        os.makedirs(os.path.dirname(write) or ".", exist_ok=True)
        with open(write, "w", encoding="utf-8") as fh:
            fh.write(f"# Traceability diagram\n\n{diagram}\n")
        print(f"==> wrote {write}  ({n_nodes} artifacts, {n_edges} links)")
    else:
        print(diagram)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
