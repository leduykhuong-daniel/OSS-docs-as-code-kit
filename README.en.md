<!-- Language: [Tiếng Việt](README.md) | [English](README.en.md) -->

# docs-as-code-kit

> A teaching kit **and** installable tools, agents, and skills for adopting **Documentation-as-Code** in product teams — Claude Code first, with best-effort Cursor & Codex support.

[![License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC--BY--4.0-lightgrey.svg)](LICENSE-CONTENT)
[![Claude Code Plugin](https://img.shields.io/badge/Claude%20Code-plugin-7C3AED.svg)](.claude-plugin/plugin.json)

<p align="center">
  <img src="assets/cheatsheet.webp" alt="Documentation-as-Code cheatsheet — principle, the golden thread BRD→…→Test, 13 commands, 4 health metrics, 5 agents" width="720">
  <br>
  <sub><em>Whole-topic cheatsheet · text version (reference / accessibility): <a href="docs/CHEATSHEET.md">docs/CHEATSHEET.md</a></em></sub>
</p>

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
| New to docs-as-code | Read the [7 fundamental lessons](docs/lessons/) in order (currently Vietnamese-first) |
| Ready to apply it | Copy [`templates/product-docs/`](templates/product-docs/) into your repo's `docs/` |
| Want a full, real example | Read [`examples/nova-superapp/`](examples/nova-superapp/) — a complete super-app documented end-to-end |
| Want the tooling | See Quick start below |
| Want to understand the repo | Every folder has a `README.md` describing its role |

### Track A — Fundamentals (7 lessons)

| # | Lesson | What you'll learn |
|---|---|---|
| 1 | [Why Docs-as-Code](docs/lessons/fundamentals/lesson-1-tai-sao-docs-as-code.md) | Principle + 4 core habits + super-app/mini-app context |
| 2 | [Writing in Markdown](docs/lessons/fundamentals/lesson-2-viet-bang-markdown.md) | Authoring, frontmatter, diagram-as-code |
| 3A | [Doc Architecture & Traceability](docs/lessons/fundamentals/lesson-3-kien-truc-tai-lieu-traceability.md) | BRD → PRD → FR → Story → Test |
| 3B | [Contract: API agreements between teams](docs/lessons/fundamentals/lesson-3b-contract-folder-repo.md) | Contract anatomy, folder/repo placement, versioning, lifecycle |
| 4 | [Git & Pull Requests for docs](docs/lessons/fundamentals/lesson-4-git-pull-request.md) | Collaborate, review docs like code |
| 5 | [Automation & Scaling](docs/lessons/fundamentals/lesson-5-tu-dong-hoa-mo-rong.md) | CI/CD, docs site, team rollout |
| 6 | [Capstone — Super-App Strategy](docs/lessons/fundamentals/lesson-6-capstone-super-app.md) | Recap + end-to-end case study |

> **Track B — Agentic Workflow** (using AI agents with docs-as-code): coming soon.

## Quick start (Claude Code)

```bash
/plugin marketplace add leduykhuong-daniel/OSS-docs-as-code-kit
/plugin install docs-as-code-kit
```

## What's inside

| Path | What it is |
|---|---|
| `docs/lessons/` | The curriculum — 7 fundamental lessons (Track A) |
| `examples/nova-superapp/` | A complete worked example — NovaApp super-app, fully documented (traceable golden thread) |
| `templates/product-docs/` | Product-docs architecture (BRD → PRD → FR/NFR → Epic → Story → Test + traceability) |
| `skills/` | Source of truth — Claude Code `SKILL.md` files |
| `commands/`, `agents/` | Slash commands and subagents |
| `AGENTS.md` | Cross-tool baseline ([agents.md](https://agents.md) standard) |
| `docs/`, `scripts/` | Supplementary docs and CI scripts |

## Contributing

This project uses a **BDFL-hybrid** model: a trusted core team has write access; everyone else contributes via pull requests with CI + review. See [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License

Dual-licensed: code under [MIT](LICENSE), content under [CC BY 4.0](LICENSE-CONTENT) (attribution required).

## Author

**Lê Duy Khương (Daniel)** — [leduykhuong.com](https://leduykhuong.com) · [GitHub](https://github.com/leduykhuong-daniel)
