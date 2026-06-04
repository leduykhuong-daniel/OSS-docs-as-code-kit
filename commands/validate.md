---
description: Validate docs — required frontmatter fields, Markdown lint, and internal/external link checks across product-docs and contracts. Reports file:line for each issue and exits non-zero on failure (CI-ready).
---

# /docs-as-code:validate

Run the machine-checkable quality gate (Lesson 5) — let the machine catch the mechanical errors
so reviewers can focus on judgement.

When invoked:

1. **Frontmatter** — every doc has its required fields (`title` + `status`; for product-docs
   also `owner` + a `traceability` block); `status` is in the allowed set.
2. **Markdown lint** — run markdownlint-cli2 over `**/docs/**/*.md` and `docs/**/*.md`.
3. **Link check** — run lychee: internal relative links resolve, external links are reachable,
   including cross-artifact traceability links.
4. Aggregate everything into **one** failure flag; print `file:line` per issue; **exit non-zero**
   if anything failed (so CI can block the merge).

The checks are implemented by `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-validate.sh" <path>` (so
the same gate runs locally and in CI). Reference the `docs-as-code-lifecycle` skill.
