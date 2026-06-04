---
description: Health audit of the docs — traceability gaps, documentation drift (docs older than code, contract↔code mismatch), and the four health metrics. Read-only; the one command to answer "what's wrong with our docs?".
---

# /docs-as-code:audit

A read-only health check that rolls up three views (Lessons 5 + 6). Run it before a release or
in a weekly review.

When invoked (run all three, or `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-audit.sh" <path>` for everything at once):

1. **Gaps** — `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-trace.sh" <path> --check`: traceability gaps
   (a requirement with no Test), dead links, orphans.
2. **Drift** — `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-drift.sh" <path>`: docs older than the code
   they describe, stale active docs, and contract↔code mismatches.
3. **Metrics** — `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-coverage.sh" <path>`: coverage / freshness /
   contribution / contract-sync.

Then present **one prioritized summary**:

- **Broken** (fix now): dead links, contract↔code mismatch.
- **At risk** (watch): gaps, stale docs, bus-factor.
- **Worst metric** trending down.

Reference the `docs-as-code-lifecycle` skill.
