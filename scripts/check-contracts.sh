#!/usr/bin/env bash
#
# check-contracts.sh — CI + local quality gate for inter-team API contracts.
#
# A "contract" is a Markdown file named *.contract.md that defines the API
# boundary between two teams (provider ↔ consumer). This script verifies every
# contract carries the minimum frontmatter a contract needs to be trustworthy:
#   id, version, status, provider, consumers
# Missing any field = the contract cannot be relied on → exit non-zero.
#
# This is the runnable companion to Lesson 6 (§5.3): every CI check must also
# run locally in seconds. Run it before opening a PR.
#
# Usage: bash scripts/check-contracts.sh
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
fail=0

# Required frontmatter fields every contract must declare.
REQUIRED_FIELDS=(id version status provider consumers)

echo "==> Verifying contracts (*.contract.md)"
# Use find (not bash 4 globstar) so this runs on macOS default bash 3.2 too.
found=0
while IFS= read -r contract; do
  found=1
  rel="${contract#"$ROOT"/}"
  missing=()
  for field in "${REQUIRED_FIELDS[@]}"; do
    # Look only inside the leading frontmatter block (first '---' fenced section).
    if ! awk '/^---[[:space:]]*$/{c++; next} c==1' "$contract" | grep -qE "^${field}:"; then
      missing+=("$field")
    fi
  done
  if [ "${#missing[@]}" -eq 0 ]; then
    echo "  OK  $rel"
  else
    echo "  ERR $rel missing frontmatter: ${missing[*]}"
    fail=1
  fi
done < <(find "$ROOT" -type f -name '*.contract.md' -not -path '*/.git/*' | sort)

if [ "$found" -eq 0 ]; then
  echo "  WARN no *.contract.md files found"
fi

if [ "$fail" -ne 0 ]; then
  echo "==> FAILED — fix contract frontmatter above before merging"; exit 1
fi
echo "==> All contracts valid"
