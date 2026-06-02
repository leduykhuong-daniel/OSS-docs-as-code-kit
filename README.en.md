<!-- Language: [Tiếng Việt](README.md) | [English](README.en.md) -->

# docs-as-code-kit

> A teaching kit **and** installable tools, agents, and skills for adopting **Documentation-as-Code** in product teams — Claude Code first, with best-effort Cursor & Codex support.

[![License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC--BY--4.0-lightgrey.svg)](LICENSE-CONTENT)

[Tiếng Việt](README.md) | **English**

> **Note:** This project's primary language is **Vietnamese** ([README.md](README.md)). This English version is a secondary mirror for international reach. Lesson content is currently Vietnamese-first.

---

## What is this?

`docs-as-code-kit` is a **reference implementation that teaches by example**. The repository is itself a working demonstration of Documentation-as-Code: its structure, commit history, pull-request flow, and CI are part of the lesson.

Two purposes at once:

1. **A teaching artifact** — for onboarding a 20–40 person team to docs-as-code practices.
2. **Installable tooling** — skills, agents, and commands you can install into Claude Code (and adapt to Cursor/Codex).

## Where to start (learning path)

| You are… | Take this path |
|---|---|
| New to docs-as-code | Read the [5 fundamental lessons](docs/lessons/) in order (currently Vietnamese-first) |
| Ready to apply it | Copy [`templates/product-docs/`](templates/product-docs/) into your repo's `docs/` |
| Want the tooling | See Quick start below |
| Want to understand the repo | Every folder has a `README.md` describing its role |

## Quick start (Claude Code)

```bash
/plugin marketplace add leduykhuong-daniel/OSS-docs-as-code-kit
/plugin install docs-as-code-kit
```

## What's inside

| Path | What it is |
|---|---|
| `docs/lessons/` | The curriculum — 5 fundamental lessons (Track A) |
| `templates/product-docs/` | Product-docs architecture (BRD → PRD → FR/NFR → Epic → Story → Test + traceability) |
| `skills/` | Source of truth — Claude Code `SKILL.md` files |
| `commands/`, `agents/` | Slash commands and subagents |
| `AGENTS.md` | Cross-tool baseline ([agents.md](https://agents.md) standard) |
| `docs/`, `scripts/` | Supplementary docs and CI scripts |

## License

Dual-licensed: code under [MIT](LICENSE), content under [CC BY 4.0](LICENSE-CONTENT) (attribution required).

## Author

**Lê Duy Khương (Daniel)** — [leduykhuong.com](https://leduykhuong.com) · [GitHub](https://github.com/leduykhuong-daniel)
