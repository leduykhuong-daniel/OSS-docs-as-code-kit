#!/usr/bin/env python3
"""Validate docs frontmatter (+ optional Markdown lint / link check).

Usage: docs-validate.py [PATH]
Exits non-zero if any frontmatter check fails. Markdown lint and link check
run only if their tools are on PATH; otherwise they are reported as skipped.
"""
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _docs_lib import iter_doc_files, parse_frontmatter  # noqa: E402

# lenient: real status values seen across the templates + example
ALLOWED_STATUS = {
    "draft", "review", "in-review", "active", "published", "deprecated",
    "approved", "ready", "accepted", "proposed", "in-progress", "done",
    "maintained", "superseded", "rejected", "implemented", "verified",
    "executing", "passed", "failed", "frozen", "cancelled", "shipped",
}


def check_frontmatter(root):
    issues = []
    n = 0
    for path in iter_doc_files(root):
        n += 1
        rel = os.path.relpath(path, root)
        with open(path, encoding="utf-8") as fh:
            fm = parse_frontmatter(fh.read())
        if not fm:
            issues.append((rel, "missing frontmatter block"))
            continue
        if not fm.get("title"):
            issues.append((rel, "missing 'title'"))
        status = fm.get("status")
        if not status:
            issues.append((rel, "missing 'status'"))
        elif status not in ALLOWED_STATUS:
            issues.append((rel, f"unknown status '{status}'"))
        norm = rel.replace("\\", "/")
        is_artifact = "product-docs" in norm and "/traceability/" not in norm
        if is_artifact:
            if not fm.get("owner"):
                issues.append((rel, "missing 'owner'"))
            if not fm.get("traceability"):
                issues.append((rel, "missing 'traceability' block"))
    return n, issues


def optional_tool(name, cmd):
    if not shutil.which(name):
        print(f"==> {name}: skipped (not installed)")
        return None
    try:
        r = subprocess.run(cmd, capture_output=True, text=True)
        ok = r.returncode == 0
        print(f"==> {name}: {'OK' if ok else 'FAILED'}")
        if not ok:
            sys.stdout.write(r.stdout)
            sys.stderr.write(r.stderr)
        return ok
    except OSError as e:
        print(f"==> {name}: error ({e})")
        return None


def main(argv):
    root = argv[1] if len(argv) > 1 and not argv[1].startswith("-") else "."
    n, issues = check_frontmatter(root)
    print(f"==> Frontmatter: {n} docs checked, {len(issues)} issue(s)")
    for rel, why in issues:
        print(f"  ERR {rel}: {why}")

    optional_tool("markdownlint-cli2", [
        "markdownlint-cli2", os.path.join(root, "**/*.md")])
    optional_tool("lychee", ["lychee", "--no-progress", root])

    if issues:
        print("==> FAILED (frontmatter)")
        return 1
    print("==> PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
