<!-- Language: [English](README.md) | [Tiếng Việt](README.vi.md) -->

# docs-as-code-kit

> A teaching kit **and** installable tools, agents, and skills for adopting **Documentation-as-Code** in product teams — Claude Code first, with best-effort Cursor & Codex support.

[![License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC--BY--4.0-lightgrey.svg)](LICENSE-CONTENT)
[![Claude Code Plugin](https://img.shields.io/badge/Claude%20Code-plugin-7C3AED.svg)](.claude-plugin/plugin.json)

**English** | [Tiếng Việt](README.vi.md)

---

## What is this?

`docs-as-code-kit` is a **reference implementation that teaches by example**. The repository is itself a working demonstration of Documentation-as-Code: its structure, commit history, pull-request flow, and CI are part of the lesson.

It serves two purposes at once:

1. **A teaching artifact** — for onboarding a 20–40 person team to docs-as-code practices.
2. **Installable tooling** — skills, agents, and commands you can install into Claude Code (and adapt to Cursor/Codex) to actually *do* docs-as-code.

## Quick start (Claude Code)

```bash
# Add the marketplace, then install the plugin
/plugin marketplace add leduykhuong-daniel/OSS-docs-as-code-kit
/plugin install docs-as-code-kit
```

Or clone and explore the structure directly:

```bash
git clone https://github.com/leduykhuong-daniel/OSS-docs-as-code-kit.git
```

## What's inside

| Path | What it is |
|------|------------|
| `skills/` | **Source of truth** — Claude Code `SKILL.md` files (the docs-as-code lessons & tools) |
| `commands/` | Slash commands |
| `agents/` | Subagents |
| `AGENTS.md` | Cross-tool baseline (Codex/Cursor/Copilot read this — [agents.md](https://agents.md) standard) |
| `.cursor/rules/` | Cursor pointer rules (best-effort) |
| `docs/` | Supplementary documentation site source |
| `examples/` | Worked examples |
| `templates/product-docs/` | Copyable **product-docs architecture** (BRD → PRD → FR/NFR → Epic → Story → Test + traceability) — every folder self-documents its role |

## Multi-tool support

- **Claude Code** — primary. Skills authored as `SKILL.md`, full plugin structure.
- **Codex / Cursor / others** — best-effort via root [`AGENTS.md`](AGENTS.md) (the cross-tool standard) + `.cursor/rules/`.

## Documentation-as-Code, in one line

> Treat documentation like source code: plain text (Markdown), versioned in Git, reviewed via pull requests, and built/validated by CI.

See [`docs/getting-started.md`](docs/getting-started.md) to begin.

## Contributing

We welcome contributions. This project uses a **BDFL-hybrid** model: a trusted core team has write access; everyone else contributes via pull requests through CI + review. See [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License

Dual-licensed to balance adoption and attribution:

- **Code** (scripts, configs, tooling) — [MIT](LICENSE)
- **Content** (skills, prompts, docs, examples) — [CC BY 4.0](LICENSE-CONTENT) (attribution required)

## Author

**Lê Duy Khương (Daniel)** — [leduykhuong.com](https://leduykhuong.com) · [GitHub](https://github.com/leduykhuong-daniel)
