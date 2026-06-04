---
description: Promote a doc through its lifecycle status (draft → review → active/published, or deprecate), updating the status field and date and logging the transition.
argument-hint: <artifact-path> [target-status]
---

# /docs-as-code:promote

Move one artifact along its lifecycle with a valid, logged transition (Lesson 5).

When invoked with `<artifact-path> [target-status]`:

1. Read the current `status`. Validate the transition
   (`draft → review → active → deprecated`; do not skip backward without an explicit note).
2. Update `status` and `date`/`updated` in the frontmatter.
3. For `active`/`published`: confirm the traceability chain is complete (has a downstream Test).
   **Warn** if the user is promoting an unverified artifact.
4. For `deprecated`: require a migration deadline and flag the consumers.
5. Log the transition (one line) for audit.

Status transitions and the audit-log line are written by
`bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-promote.sh" <artifact-path> [target-status]`.
Reference the `docs-as-code-lifecycle` skill.
