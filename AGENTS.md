# AGENTS.md

> Cross-tool baseline for AI coding agents (Codex, Cursor, Copilot, Gemini, Aider, and others
> that follow the [agents.md](https://agents.md) standard). Claude Code reads its richer
> configuration from the plugin structure (`.claude-plugin/`, `skills/`); this file is the
> portable lowest-common-denominator so other tools still get useful context.

## Project

**docs-as-code-kit** — a teaching kit and installable tooling for adopting
Documentation-as-Code. The repository is a self-exemplifying reference: its own structure,
git history, and CI demonstrate the practice it teaches.

## Core principle

Treat documentation like source code: plain-text Markdown, versioned in Git, reviewed via
pull requests, validated by CI.

## Where things live

- `skills/<name>/SKILL.md` — source of truth for each lesson/tool (Claude Code skill format).
- `commands/`, `agents/` — Claude Code slash commands and subagents.
- `docs/` — supplementary documentation.
- `examples/` — worked examples.

## How to help in this repo

- Keep docs and the code they describe in the **same** change (one PR).
- New skills go under `skills/<kebab-name>/SKILL.md` with valid frontmatter (`name`,
  `description`) and at least one worked example.
- Prefer clarity over cleverness — this is a teaching artifact; readers are learning.
- Run `scripts/validate-skills.sh` before opening a PR.

## Conventions

- Markdown, sentence-length kept readable.
- Bilingual where audience-facing (English + Vietnamese).
- Author / attribution string: **Lê Duy Khương (Daniel)**.

## License

Code: MIT (`LICENSE`). Content: CC BY 4.0 (`LICENSE-CONTENT`).
