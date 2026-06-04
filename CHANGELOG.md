# Changelog

All notable changes to this project are documented here. Format based on
[Keep a Changelog](https://keepachangelog.com/); versioning follows
[Semantic Versioning](https://semver.org/).

## [0.4.1] - 2026-06-04

### Added
- **Cheatsheet** — `docs/CHEATSHEET.md` (text SSOT: principle, golden thread, 13 commands, status
  lifecycle, 4 health metrics, 5 agents, contracts, 7 lessons) and a rendered hero image
  `assets/cheatsheet.webp` (WebP, ~136 KB — compressed from the 1.3 MB PNG, visually identical),
  injected at the top of both READMEs (VI + EN) with a text-version link for reference/accessibility.

## [0.4.0] - 2026-06-04

### Added
- **4 specialist agents** (1 → 5):
  - `traceability-auditor` — whole-repo trace audit with a coverage scorecard and a
    READY/AT-RISK/BLOCKED verdict (deeper than the per-PR `docs-reviewer`).
  - `contract-breaking-detector` — classifies a contract change breaking/non-breaking, lists
    affected consumers, and produces the migration-notification checklist.
  - `migration-planner` — surveys a legacy doc corpus and produces a tier-sequenced migration plan.
  - `onboarding-coach` — assesses a team's maturity and delivers a tailored 2–4 week adoption roadmap.
- **3 topic skills** (2 → 5): `docs-as-code-ci-setup` (wire the validate gate into GitHub Actions /
  GitLab / generic CI, with copyable `references/ci-examples.md`), `docs-as-code-at-scale`
  (multi-team / super-app patterns), `docs-as-code-metrics` (the four health metrics, how each is
  computed and what to do when it slips).
- **3 commands** (10 → 13): `docs-as-code:diagram` (render the traceability chains as a Mermaid
  flowchart — backed by the new `scripts/docs-diagram.sh`, tested against the example),
  `docs-as-code:publish` (build a static docs site with VitePress/MkDocs), and `docs-as-code:onboard`
  (delegates to the `onboarding-coach` agent).
- `scripts/docs-diagram.sh` + `docs-diagram.py` — Mermaid traceability renderer (stdlib only,
  reuses `_docs_lib`).

## [0.3.0] - 2026-06-04

### Added
- **`docs-as-code:migrate <source>` command (10th)** — bring an existing legacy document
  (Word / PDF / Confluence export / scattered Markdown) into the product-docs structure: classify
  the artifact type, convert to Markdown, scaffold via `docs-new.sh`, link traceability, and report
  a needs-human-review list. Closes the "we already have docs in Word/Confluence" onboarding gap
  that `init` only gestured at.
- **`templates/CONTRIBUTING.md`** — a product-docs PR-workflow skeleton that `docs-as-code:init`
  copies to the target repo root (the golden "changed-together" rule, the new→validate→review→promote
  flow, CODEOWNERS/consumer review, and a pre-push checklist).

### Verified
- Portability fix (0.2.1) confirmed end-to-end by running the scripts from a foreign cwd with
  `CLAUDE_PLUGIN_ROOT` set: `init --assess` and `new brd` resolved and operated on the target repo,
  while the old relative path reproduced the original "No such file or directory" failure.

## [0.2.1] - 2026-06-04

### Fixed
- **Plugin portability (ship-blocker)** — every command and the `docs-reviewer` agent invoked its
  scripts with a relative path (`bash scripts/docs-*.sh`), which only resolved when running from a
  checkout of this kit. Installed via a marketplace the cwd is the *user's* repo, so the scripts
  were never found. All script and template references now use `${CLAUDE_PLUGIN_ROOT}/…` (the user's
  `<path>` argument still targets their own repo).

### Changed
- **Command copy cleanup** — removed internal planning vocabulary ("(P2)", "Logic →", "Defer to",
  "generalizes the repo's own") that was leaking into user-facing command bodies.
- **`docs-as-code-lifecycle` skill description** — reframed from "operating a lifecycle" (which
  claimed teaching and collided with `docs-as-code-intro` + the `learn` command) to "acting on a
  repo", with an explicit deferral to `docs-as-code-intro` for first-time introductions.
- **`marketplace.json`** — trimmed the plugin entry to `name`/`source`/`category`; `plugin.json` is
  now the single source of truth for version/description/keywords (removes drift).

### Added
- `skills/docs-as-code-lifecycle/references/frontmatter-schema.md` — the required-field contract
  enforced by `docs-validate.sh` (title/status + owner/traceability for product-docs artifacts,
  the full allowed `status` set, and the `traceability` block shape).
- CI-wiring + CODEOWNERS pointer in the lifecycle skill's routing section.

## [0.2.0] - 2026-06-02

### Added
- **`docs-as-code:*` command suite (9)** — `init`, `learn`, `new`, `trace`, `contract`, `validate`,
  `audit`, `review`, `promote`: one thin command per lifecycle stage, backed by runnable `scripts/`.
- **`docs-as-code-lifecycle` skill** — routes intent to the right command; documents the
  lifecycle → command → script map.
- **`docs-reviewer` agent** — BLOCK/FLAG/PASS review of a docs change (validate + trace + drift +
  the docs/code/contract "changed together" rule).
- **Lesson 3B — Contract** — inter-team API contracts (folder/repo layout, anatomy, versioning).

### Changed
- Namespaced the plugin to `docs-as-code:*`; consolidated to 9 commands.
- `AGENTS.md` + Cursor rules now map `docs-as-code:*` to the underlying `scripts/`.

## [0.1.0] - 2026-06-02

### Added
- **Track A curriculum** — 6 fundamental lessons (`docs/lessons/fundamentals/lesson-1` → `lesson-6-capstone`): why docs-as-code, Markdown authoring, doc architecture & traceability, Git & pull requests, automation & scaling, and a super-app capstone with an end-to-end case study.
- **`examples/nova-superapp/`** — a complete worked example: the fictional NovaApp super-app documented end-to-end with a traceable golden thread (BRD → PRD → FR/NFR → ADR → Epic → Story → Test + API contracts), CODEOWNERS, and a CI workflow.
- `scripts/check-contracts.sh` — CI + local check that every `*.contract.md` has required frontmatter; wired into the `validate` workflow.
- Initial scaffold: Claude Code plugin structure (`.claude-plugin/plugin.json`, `marketplace.json`).
- First skill: `docs-as-code-intro`.
- `/docs-init` command.
- Cross-tool baseline `AGENTS.md` + Cursor pointer rules.
- Bilingual README (English + Tiếng Việt).
- Dual licensing: code under MIT, content under CC BY 4.0.
- Governance: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `MAINTAINERS.md`, `CODEOWNERS`.
- CI: `validate-skills.sh` + GitHub Actions `validate` workflow.
- `templates/product-docs/` — copyable product-docs architecture (BRD → PRD → FR/NFR → Epic → Story → Test + traceability matrix), 30 files, every folder self-documented. All examples use the fictional "NovaApp" super-app (no proprietary data).
