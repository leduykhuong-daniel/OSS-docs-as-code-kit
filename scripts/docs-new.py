#!/usr/bin/env python3
"""Create a new product-docs artifact from its template.

Usage: docs-new.py <type> <slug> [--root PATH] [--owner NAME]
  type: brd|prd|fr|nfr|adr|epic|story|test
Frontmatter id/status/date are pre-filled; you fill title/owner/traceability/body.
"""
import datetime
import os
import re
import sys

TYPES = {
    "brd": ("00-discovery/brd", "_TEMPLATE-brd.md", "BRD"),
    "prd": ("01-product/prd", "_TEMPLATE-prd.md", "PRD"),
    "fr": ("02-requirements/functional", "_TEMPLATE-fr.md", "FR"),
    "nfr": ("02-requirements/non-functional", "_TEMPLATE-nfr.md", "NFR"),
    "adr": ("03-design/adr", "_TEMPLATE-adr.md", "ADR"),
    "epic": ("04-delivery/epics", "_TEMPLATE-epic.md", "EPIC"),
    "story": ("04-delivery/stories", "_TEMPLATE-user-story.md", "STORY"),
    "test": ("04-delivery/test-plans", "_TEMPLATE-test-plan.md", "TEST"),
}


def next_num(folder, prefix):
    mx = 0
    if os.path.isdir(folder):
        for f in os.listdir(folder):
            m = re.match(prefix + r"-(\d+)", f)
            if m:
                mx = max(mx, int(m.group(1)))
    return mx + 1


def get_opt(argv, name, default=None):
    return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else default


def main(argv):
    pos = [a for a in argv[1:] if not a.startswith("--")
           and argv[argv.index(a) - 1] not in ("--root", "--owner")]
    if len(pos) < 2:
        print("usage: docs-new <type> <slug> [--root PATH] [--owner NAME]", file=sys.stderr)
        return 2
    typ, slug = pos[0].lower(), pos[1]
    root = get_opt(argv, "--root", ".")
    owner = get_opt(argv, "--owner")
    if typ not in TYPES:
        print(f"unknown type '{typ}'. one of: {', '.join(TYPES)}", file=sys.stderr)
        return 2

    stage, tmpl_name, prefix = TYPES[typ]
    kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    tmpl = os.path.join(kit, "templates/product-docs", stage, tmpl_name)
    target_dir = os.path.join(root, "docs/product-docs", stage)
    os.makedirs(target_dir, exist_ok=True)

    aid = f"{prefix}-{next_num(target_dir, prefix):03d}"
    out = os.path.join(target_dir, f"{aid}-{slug}.md")
    if os.path.exists(out):
        print(f"refusing to overwrite {out}", file=sys.stderr)
        return 1

    if os.path.exists(tmpl):
        text = open(tmpl, encoding="utf-8").read()
    else:
        text = "---\nid: \ntitle: \nstatus: \nowner: \ndate: \n---\n\n# \n"
    today = os.environ.get("DOCS_DATE") or datetime.date.today().isoformat()
    text = re.sub(r"(?m)^id:.*$", f"id: {aid}", text, count=1)
    text = re.sub(r"(?m)^status:.*$", "status: draft", text, count=1)
    if re.search(r"(?m)^date:", text):
        text = re.sub(r"(?m)^date:.*$", f'date: "{today}"', text, count=1)
    if owner and re.search(r"(?m)^owner:", text):
        text = re.sub(r"(?m)^owner:.*$", f"owner: {owner}", text, count=1)
    open(out, "w", encoding="utf-8").write(text)

    print(f"==> created {os.path.relpath(out, root)}  (id {aid}, status draft)")
    print("    next: fill title, owner, traceability.upstream, and the body")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
