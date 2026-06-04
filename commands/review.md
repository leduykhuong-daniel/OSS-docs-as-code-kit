---
description: Prepare a docs pull request — verify docs+code+(contract) changed together, assign the right reviewers (CODEOWNERS, including contract consumers), and generate a PR description (what/why/impact/migration).
---

# /docs-as-code:review

Get a docs change ready for review the same way code is (Lesson 4) — so doc drift is caught at
the gate, not after.

When invoked (operating on the current branch diff):

1. **Three-part rule** — if code behavior changed, the related contract is updated; if a contract
   changed, the related FR/test is updated. Warn on any missing leg.
2. **Reviewers** — from `CODEOWNERS`, list who must review. If a contract changed, ensure its
   **consumers** are assigned (they confirm "we know and will migrate").
3. **PR description** — generate it: *What changed / Why / Who is impacted / Breaking? /
   Migration deadline*.
4. **Checklist** — print the three boxes: code↔contract together, contract↔docs together,
   breaking → consumers assigned + deadline set.

The diff analysis and PR-description scaffold run via
`bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-review-prep.sh"`. Reference the `docs-as-code-lifecycle` skill.
