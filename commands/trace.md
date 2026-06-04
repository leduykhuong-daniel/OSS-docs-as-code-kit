---
description: Build or verify the cross-artifact traceability matrix from frontmatter — surface gaps (a missing Test = an unverified requirement), broken ID links, and orphaned artifacts.
---

# /docs-as-code:trace

Build/refresh the traceability matrix for the product-docs in this repo, or verify an existing one.

When invoked:

1. Scan `**/product-docs/**/*.md` frontmatter `traceability:` (`upstream` / `downstream`).
2. Reconstruct each chain: BRD → PRD → FR/NFR → (Contract) → Epic → Story → Test.
3. Write/update `traceability/TRACE-matrix.md`. Flag, do not hide:
   - **empty Test cell** → requirement not verified (a gap),
   - **dead ID link** → upstream/downstream points to a non-existent artifact,
   - **orphan** → artifact no chain references.
4. For a super-app, add **Mini-app** and **Contract** columns so you can see which team owns a
   thread and who consumes which contract (filter by contract = the migration list).

Mirror the lesson: a gap in the matrix is surfaced, never silently passed. The scan/build logic
runs via `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-trace.sh" <path>`.
Reference the `docs-as-code-lifecycle` skill.
