---
description: Detect documentation drift — docs older than the code they describe, status/freshness problems, and (super-app) contracts whose provider code no longer matches. Flags suspected-stale docs before they cause a "Minh incident".
---

# /docs-drift

Find docs that have likely rotted — Lesson 1's failure mode, detected automatically instead of
in production.

When invoked:

1. **Stale-vs-code** — for each doc, compare its last-commit date with the last-commit date of
   the code directory it documents; flag docs significantly older than their code.
2. **Freshness** — flag `status: active`/`published` docs untouched for more than N months.
3. **Contract↔code** — for each contract, verify the provider code still satisfies it (e.g. a
   required field is actually enforced); flag mismatches. This is the CI "layer ③" from Lesson 6.
4. Output a **ranked list** of suspected drift with the reason and a suggested action.

Defer detection to `scripts/docs-drift.sh` and `scripts/check-contracts.sh` (P2). Reference the
`docs-as-code-lifecycle` skill.
