---
description: Assess the current repo for docs-as-code readiness (git, docs/, CI, templates), then scaffold the product-docs structure and a minimal CI check.
---

# /docs-as-code:init

Set up Documentation-as-Code on the current repository — assess first, then scaffold.

When invoked:

1. **Assess** — run `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-init.sh" --assess` (or inspect
   manually): is this a git repo? is there a `docs/` folder? a CI workflow? are the product-docs
   templates present? a `CONTRIBUTING.md`? Report a short readiness checklist before changing anything.
2. **Scaffold** — copy `${CLAUDE_PLUGIN_ROOT}/templates/product-docs/` into the repo's `docs/` (00-discovery →
   04-delivery + traceability), add a `docs/index.md`, and copy
   `${CLAUDE_PLUGIN_ROOT}/templates/CONTRIBUTING.md` to the repo root (the PR-based docs workflow
   skeleton — fill the `<placeholders>` and drop the leading HTML comment).
3. **CI** — propose one CI check (markdownlint, a link-checker, or `/docs-as-code:validate`)
   appropriate to the project's stack.
4. **First doc** — offer to convert one existing important document (runbook / onboarding guide)
   to Markdown, or run `/docs-as-code:new brd <slug>` to start the first traceability chain.

Keep changes minimal and reversible; explain each step so the user learns the pattern.
Reference the `docs-as-code-lifecycle` skill; for the underlying principle see `docs-as-code-intro`.
