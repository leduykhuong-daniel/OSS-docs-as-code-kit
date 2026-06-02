#!/usr/bin/env bash
#
# validate-skills.sh — CI + local quality gate for docs-as-code-kit.
# Checks that every skill has a SKILL.md with required frontmatter, and that
# the plugin manifest is valid JSON. Exit non-zero on any failure.
#
# Usage: bash scripts/validate-skills.sh
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
fail=0

echo "==> Validating plugin manifest"
if command -v python3 >/dev/null 2>&1; then
  python3 -c "import json,sys; json.load(open('$ROOT/.claude-plugin/plugin.json'))" \
    && echo "  OK  .claude-plugin/plugin.json is valid JSON" \
    || { echo "  ERR .claude-plugin/plugin.json is not valid JSON"; fail=1; }
  python3 -c "import json,sys; json.load(open('$ROOT/.claude-plugin/marketplace.json'))" \
    && echo "  OK  .claude-plugin/marketplace.json is valid JSON" \
    || { echo "  ERR .claude-plugin/marketplace.json is not valid JSON"; fail=1; }
else
  echo "  WARN python3 not found — skipping JSON validation"
fi

echo "==> Validating skills"
shopt -s nullglob
found=0
for skill_dir in "$ROOT"/skills/*/; do
  found=1
  name="$(basename "$skill_dir")"
  md="$skill_dir/SKILL.md"
  if [ ! -f "$md" ]; then
    echo "  ERR skills/$name/ has no SKILL.md"; fail=1; continue
  fi
  # Frontmatter must contain name: and description:
  if ! grep -qE '^name:' "$md"; then
    echo "  ERR skills/$name/SKILL.md missing 'name:' frontmatter"; fail=1
  fi
  if ! grep -qE '^description:' "$md"; then
    echo "  ERR skills/$name/SKILL.md missing 'description:' frontmatter"; fail=1
  fi
  if grep -qE '^name:' "$md" && grep -qE '^description:' "$md"; then
    echo "  OK  skills/$name"
  fi
done

if [ "$found" -eq 0 ]; then
  echo "  WARN no skills found under skills/"
fi

if [ "$fail" -ne 0 ]; then
  echo "==> FAILED"; exit 1
fi
echo "==> All checks passed"
