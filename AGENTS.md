# AGENTS.md

> Cross-tool baseline for AI coding agents (Codex, Cursor, Copilot, Gemini, Aider, and others
> that follow the [agents.md](https://agents.md) standard). Claude Code reads its richer
> configuration from the plugin structure (`.claude-plugin/`, `skills/`, `commands/`); this file
> is the portable lowest-common-denominator so other tools still get useful context **and the
> same runnable tooling**.

## Project

**docs-as-code** — a teaching kit and installable tooling for adopting Documentation-as-Code.
The repository is a self-exemplifying reference: its own structure, git history, and CI
demonstrate the practice it teaches.

## Core principle

Treat documentation like source code: plain-text Markdown, versioned in Git, reviewed via
pull requests, validated by CI.

## Where things live

- `skills/<name>/SKILL.md` — source of truth for each lesson/tool (Claude Code skill format).
- `commands/`, `agents/` — Claude Code slash commands and the `docs-reviewer` subagent.
- `scripts/` — **the runnable logic** (Python stdlib + bash wrappers). This is what every tool
  shares; the Claude Code commands are thin wrappers over these.
- `docs/`, `examples/`, `templates/` — curriculum, worked example, copyable structure.

## Docs-as-Code lifecycle tooling (run these directly)

In Claude Code these are slash commands (`docs-as-code:<name>`). In any other tool, run the
**same** script — one implementation, every front-end:

| Intent | Claude Code | Run anywhere |
|--------|-------------|--------------|
| Learn / teach docs-as-code | `docs-as-code:learn` | read `skills/docs-as-code-intro/SKILL.md` + `docs/lessons/` |
| Onboard a team (maturity → roadmap) | `docs-as-code:onboard` | Claude-driven (assess via `docs-init.sh`, then `onboarding-coach` agent) |
| Assess + scaffold a repo | `docs-as-code:init` | `bash scripts/docs-init.sh --assess [PATH]` |
| Migrate a legacy doc in | `docs-as-code:migrate` | Claude-driven (classify → convert → `bash scripts/docs-new.sh ...`) |
| Create an artifact | `docs-as-code:new` | `bash scripts/docs-new.sh <type> <slug> [--root PATH]` |
| Traceability matrix | `docs-as-code:trace` | `bash scripts/docs-trace.sh [PATH] [--check]` |
| Create / version a contract | `docs-as-code:contract` | `bash scripts/docs-contract.sh new\|bump ...` |
| Validate (CI gate) | `docs-as-code:validate` | `bash scripts/docs-validate.sh [PATH]` |
| Health audit (gaps+drift+metrics) | `docs-as-code:audit` | `bash scripts/docs-audit.sh [PATH]` |
| Prepare a docs PR | `docs-as-code:review` | `bash scripts/docs-review-prep.sh [--base REF]` |
| Promote a doc's status | `docs-as-code:promote` | `bash scripts/docs-promote.sh <path> [status]` |
| Traceability diagram (Mermaid) | `docs-as-code:diagram` | `bash scripts/docs-diagram.sh [PATH] [--write FILE]` |
| Build a static docs site | `docs-as-code:publish` | Claude-driven (scaffold VitePress/MkDocs over `docs/`) |

All scripts are Python 3 standard library only (no install) and exit non-zero on failure where
relevant, so they drop straight into any CI.

> The `bash scripts/…` paths above assume your working directory is a checkout of this kit. When
> the kit is consumed as an installed Claude Code plugin, the slash commands resolve the scripts
> via `${CLAUDE_PLUGIN_ROOT}` automatically — you do not need to.

## How to help in this repo

- Keep docs and the code they describe in the **same** change (one PR).
- New skills go under `skills/<kebab-name>/SKILL.md` with valid frontmatter (`name`,
  `description`) and at least one worked example.
- Prefer clarity over cleverness — this is a teaching artifact; readers are learning.
- Before opening a PR: `bash scripts/docs-validate.sh` and `bash scripts/docs-trace.sh --check`.

## Conventions

- Markdown, sentence-length kept readable.
- Bilingual where audience-facing (English + Vietnamese); lessons are Vietnamese-primary.
- Author / attribution string: **Lê Duy Khương (Daniel)**.

## License

Code: MIT (`LICENSE`). Content: CC BY 4.0 (`LICENSE-CONTENT`).
