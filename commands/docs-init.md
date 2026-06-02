---
description: Bootstrap docs-as-code on the current project — create a docs/ folder, a CONTRIBUTING skeleton, and a minimal CI link/lint check.
---

# /docs-init

Bootstrap Documentation-as-Code on the current repository.

When invoked, help the user:

1. Create a `docs/` folder with an `index.md` and a `getting-started.md` stub.
2. Add a `CONTRIBUTING.md` skeleton describing the PR-based docs workflow.
3. Propose one CI check (Markdown lint or link-checker) appropriate to the project's stack.
4. Convert one existing important document (runbook / onboarding guide) to Markdown as the
   first worked example.

Keep changes minimal and reversible. Explain each step so the user learns the pattern.
Reference the `docs-as-code-intro` skill for the underlying principle.
