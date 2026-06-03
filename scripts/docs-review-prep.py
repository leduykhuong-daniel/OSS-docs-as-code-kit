#!/usr/bin/env python3
"""Prepare a docs pull request from the current branch's changes.

Usage: docs-review-prep.py [--base REF]
  Categorizes changed files (code / contract / docs), checks the
  "changed together" rule, lists CODEOWNERS reviewers for changed paths,
  and prints a PR-description template.
"""
import os
import subprocess
import sys

CODE_EXT = (".ts", ".tsx", ".js", ".jsx", ".py", ".go", ".java", ".rb", ".rs")


def changed_files(base):
    files = set()
    try:
        rng = subprocess.check_output(
            ["git", "diff", "--name-only", f"{base}...HEAD"],
            stderr=subprocess.DEVNULL, text=True)
        files |= {f for f in rng.splitlines() if f.strip()}
    except subprocess.CalledProcessError:
        pass
    for arg in (["--name-only"], ["--cached", "--name-only"]):
        try:
            out = subprocess.check_output(["git", "diff"] + arg, stderr=subprocess.DEVNULL, text=True)
            files |= {f for f in out.splitlines() if f.strip()}
        except subprocess.CalledProcessError:
            pass
    return sorted(files)


def categorize(files):
    code, contract, docs = [], [], []
    for f in files:
        if "/contracts/" in f or f.startswith("contracts/"):
            contract.append(f)
        elif f.endswith(CODE_EXT) or "/src/" in f:
            code.append(f)
        elif f.endswith(".md"):
            docs.append(f)
    return code, contract, docs


def owners_for(files, root="."):
    co = os.path.join(root, "CODEOWNERS")
    if not os.path.exists(co):
        return {}
    rules = []
    for line in open(co, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        pat, *owners = line.split()
        rules.append((pat.strip("/"), owners))
    result = {}
    for f in files:
        for pat, owners in rules:
            if pat == "*" or pat in f:
                result.setdefault(f, set()).update(owners)
    return result


def main(argv):
    base = argv[argv.index("--base") + 1] if "--base" in argv else "main"
    files = changed_files(base)
    code, contract, docs = categorize(files)

    print(f"==> Changed: {len(code)} code · {len(contract)} contract · {len(docs)} docs\n")
    warnings = []
    if code and not contract and any("/src/" in c for c in code):
        warnings.append("code changed but no contract updated — did an API boundary move?")
    if contract and not docs:
        warnings.append("contract changed but no docs/FR/test updated — drift risk")
    for w in warnings:
        print(f"  ⚠️  {w}")
    if not warnings and files:
        print("  ✓ docs/code/contract appear to move together")

    if contract:
        owners = owners_for(contract)
        print("\n==> Reviewers for changed contracts (assign these):")
        for f, who in owners.items():
            print(f"    {f}: {', '.join(sorted(who)) or '(no CODEOWNERS rule)'}")

    print("\n==> PR description template\n")
    print("**What changed:** ...")
    print("**Why:** ...")
    print("**Who's impacted:** " + (", ".join(contract) if contract else "(internal)"))
    print("**Breaking?:** yes/no — if yes, migration deadline: ...")
    print("\n**Checklist**")
    print("- [ ] code ↔ contract changed together")
    print("- [ ] contract ↔ docs (FR/test) changed together")
    print("- [ ] breaking → consumers assigned as reviewers + deadline set")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
