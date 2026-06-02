# Changelog

All notable changes to this project are documented here. Format based on
[Keep a Changelog](https://keepachangelog.com/); versioning follows
[Semantic Versioning](https://semver.org/).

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
