---
description: Onboard a team to Documentation-as-Code — assess their repo's current doc maturity, then produce a tailored adoption roadmap (which lessons, which commands first, a two-to-four-week rollout). For a team that wants to adopt docs-as-code but does not know where to start.
argument-hint: [repo-path]
---

# /docs-as-code:onboard

Give a team a concrete starting path, tuned to where they actually are — not a generic lecture.
This command delegates the assessment and planning to the `onboarding-coach` agent.

When invoked:

1. **Assess** — run `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-init.sh" --assess <repo>` and look at
   what docs already exist and in what shape (Word/wiki, scattered Markdown, structured).
2. **Coach** — hand off to the `onboarding-coach` agent, which places the team on a maturity ladder
   (0 docs-in-Word → 3 structured+CI+reviews), maps each gap to the right Track A lesson, and
   sequences the first commands (almost always `init` → `migrate` one doc → `new` → `validate` → CI).
3. **Deliver the roadmap** — a week-by-week rollout (typically 2–4 weeks) with one concrete outcome
   per week and the success signal for each (e.g. "validate gate green on every PR").

Keep week one tiny — converting ONE real document and getting the gate green beats a big-bang
restructure that stalls. Reference the `docs-as-code-intro` skill for the principle and
`docs-as-code-lifecycle` for the toolset.
