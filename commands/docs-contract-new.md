---
description: Create a new inter-team API contract document (provider, consumers, version, traceability) — the single source of truth that both provider and consumer docs defer to.
argument-hint: <provider> <api-name>
---

# /docs-contract-new

Create a versioned API contract at a team boundary (Lesson 6).

When invoked with `<provider> <api-name>`:

1. Create the contract file:
   - subfolder layout (large repos): `contracts/<provider>/<api-name>-v1.md`, or
   - flat layout (small repos): `contracts/<provider>-<api-name>.contract.md`.
2. Frontmatter: `id`, `version: 1.0.0`, `status: draft`, `provider`, `consumers: []`,
   `traceability.upstream` (the FR/BRD that motivates it).
3. Body skeleton: **Endpoint**, **Request fields** (mark each required/optional),
   **Success response**, **Error table** (code → when → what the consumer must do),
   **Migration**, **Version history**.
4. Remind the user: the provider owns the contract; consumers are pulled into review via
   `CODEOWNERS` (see `/docs-review-prep`). Do not let provider/consumer docs re-describe the
   fields — they must point here to avoid drift.

Reference the `docs-as-code-lifecycle` skill. Logic → `scripts/docs-contract.sh` (P2).
