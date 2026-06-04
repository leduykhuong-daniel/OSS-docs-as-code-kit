---
description: Create or version an inter-team API contract. `new <provider> <api>` scaffolds a versioned contract; `bump <path> [--breaking]` raises the version (breaking = new major + consumer-notification checklist).
argument-hint: new <provider> <api> | bump <contract-path> [--breaking] [--deadline DATE]
---

# /docs-as-code:contract

Manage versioned API contracts at team boundaries (Lessons 3B + 6).

**`new <provider> <api>`** — scaffold `contracts/<provider>-<api>.contract.md`: frontmatter
(id, `version: 1.0.0`, provider, consumers, traceability) and a body skeleton (Endpoint,
Request fields, Success response, Error table, Migration, Version history). The provider owns
it; consumer docs point here and never re-describe the fields.

**`bump <contract-path> [--breaking] [--deadline DATE]`** — classify the change:

- **non-breaking** (new *optional* field / new error) → bump minor, same file, changelog row;
- **breaking** (new *required* field, type change, removed endpoint) → bump major, mark the
  old version deprecated, and print the consumer-notification checklist (who migrates, by when).

Golden rule: **adding a required field is ALWAYS breaking** — the exact Lesson 1 mistake.

Scaffolding and version bumps run via `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-contract.sh" new|bump ...`.
Reference the `docs-as-code-lifecycle` skill.
