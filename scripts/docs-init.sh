#!/usr/bin/env bash
# docs-as-code:init — assess a repo's docs-as-code readiness.
# Usage: docs-init.sh [--assess] [PATH]
set -uo pipefail
ROOT="."
for a in "$@"; do
  [ "$a" != "--assess" ] && ROOT="$a"
done
cd "$ROOT" 2>/dev/null || { echo "path not found: $ROOT" >&2; exit 1; }

echo "==> docs-as-code readiness: $(pwd)"
[ -d .git ] && echo "  ✓ git repository" || echo "  ✗ not a git repo — run 'git init' first"
[ -d docs ] && echo "  ✓ docs/ exists" || echo "  • no docs/ — will scaffold"
if ls .github/workflows/*.y*ml >/dev/null 2>&1; then
  echo "  ✓ CI workflow present"
else
  echo "  • no CI workflow — add one (docs-validate)"
fi
if [ -d templates/product-docs ] || [ -d docs/product-docs ]; then
  echo "  ✓ product-docs structure/templates present"
else
  echo "  • no product-docs structure — scaffold from kit templates"
fi
[ -f CONTRIBUTING.md ] && echo "  ✓ CONTRIBUTING.md present" || echo "  • no CONTRIBUTING.md — add skeleton"

echo
echo "==> next: scaffold docs/, add CI (docs-validate), then '/docs-as-code:new brd <slug>'"
