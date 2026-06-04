#!/usr/bin/env bash
# docs-as-code:audit — health rollup: traceability gaps + drift + metrics.
# Read-only / advisory (always exits 0). Use the individual --check scripts for CI gates.
set -uo pipefail
ROOT="${1:-.}"
here="$(cd "$(dirname "$0")" && pwd)"

echo "######## 1. GAPS (traceability) ########"
bash "$here/docs-trace.sh" "$ROOT" --check || true

echo
echo "######## 2. DRIFT ########"
bash "$here/docs-drift.sh" "$ROOT" || true

echo
echo "######## 3. METRICS ########"
bash "$here/docs-coverage.sh" "$ROOT" || true

echo
echo "==> audit complete (advisory). For a CI gate use: docs-trace.sh <path> --check"
