---
description: Version an existing contract — classify the change as breaking or non-breaking, then bump minor (same file) or create a new major version with the old one deprecated and consumers notified.
argument-hint: <contract-path>
---

# /docs-contract-bump

Evolve a contract with discipline (Lesson 6 — contract lifecycle).

When invoked with `<contract-path>`:

1. Determine the intended change and classify it:
   - **Non-breaking** (new *optional* field, new error code) → bump **minor** (v2.0 → v2.1),
     same file, add a changelog entry. Consumers keep working.
   - **Breaking** (new *required* field, type change, removed endpoint) → new **major** version.
2. Breaking path:
   - create `<api>-vN+1.md`; mark the old version `status: deprecated` with a **migration deadline**;
   - list **every** consumer that must migrate;
   - suggest the branch name `contract/<provider>/<api>-vN+1`.
3. Update **Version history** + `traceability`.
4. Print the consumer-notification checklist: who must migrate, by when.

Surface the golden rule: **adding a required field is ALWAYS a breaking change** — the exact
mistake from Lesson 1. Reference the `docs-as-code-lifecycle` skill. Logic → `scripts/docs-contract.sh` (P2).
