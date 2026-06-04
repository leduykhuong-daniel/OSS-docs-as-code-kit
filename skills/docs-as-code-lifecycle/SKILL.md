---
name: docs-as-code-lifecycle
description: Use when operating a Documentation-as-Code lifecycle — introducing/teaching docs-as-code, assessing and scaffolding a repo, authoring BRD/PRD/FR/NFR/ADR/Epic/Story/Test artifacts, building a traceability matrix, managing inter-team API contracts, validating frontmatter/links, auditing gaps and drift, preparing a docs pull request, or promoting a doc's status. Routes to the docs-as-code:* commands.
---

# Docs-as-Code Lifecycle

This skill operationalizes the Track A curriculum: each command automates **one stage** of the
docs-as-code lifecycle. The commands are **thin wrappers** — the runnable logic lives in
`scripts/` so every check also runs locally in one `bash` command (Lesson 5), and Cursor/Codex
can reuse the same scripts via `AGENTS.md` without re-implementing anything.

## Lifecycle → command map (`docs-as-code:*`)

| Stage | Command | What it does | Script | Lesson |
|-------|---------|--------------|--------|--------|
| **Learn** | `docs-as-code:learn` | Introduce + teach docs-as-code; walk the curriculum | — (teaching) | 1 |
| **Init** | `docs-as-code:init` | Assess repo readiness, then scaffold `product-docs/` + CI | `docs-init.sh` | 3 |
| **Author** | `docs-as-code:new <type> <slug>` | Create an artifact from its template, frontmatter pre-filled | `docs-new.sh` | 2, 3 |
| **Trace** | `docs-as-code:trace` | Build/verify the traceability matrix; gaps, dead links, orphans | `docs-trace.sh` | 3 |
| **Contract** | `docs-as-code:contract new\|bump` | Create or version an inter-team API contract | `docs-contract.sh` | 3B, 6 |
| **Quality** | `docs-as-code:validate` | Frontmatter + Markdown lint + link check (CI-ready) | `docs-validate.sh` | 5 |
| **Audit** | `docs-as-code:audit` | Health rollup: gaps + drift + four metrics | `docs-audit.sh` | 1, 5, 6 |
| **Workflow** | `docs-as-code:review` | "docs + code + contract in one PR" check + assign reviewers | `docs-review-prep.sh` | 4 |
| **Lifecycle** | `docs-as-code:promote <artifact>` | Transition status draft → review → active/deprecated | `docs-promote.sh` | 5 |

## Principles

- **Thin wrapper.** Commands orchestrate; the logic lives in `scripts/` and is runnable
  locally (`bash scripts/docs-*.sh`). A check you cannot run at your terminal is not done.
- **Frontmatter is the source of truth.** Traceability, status, and ownership are all read
  from YAML frontmatter — never from a side database.
- **Surface, don't hide.** Gaps, drift, and broken links are reported, never silently skipped.
  A missing Test cell is a coverage hole shown on purpose.
- **Cross-tool by design.** Claude Code first. `AGENTS.md` exposes the same `scripts/` to
  Cursor/Codex so there is one implementation, several front-ends.

## How to route

Map the user's intent to a command and invoke it. Someone *new* → `docs-as-code:learn`. Setting
up a repo → `docs-as-code:init`. Day-to-day authoring → `new` / `trace` / `contract`. Before a
release or weekly review → `audit`. Shipping a change → `review` → `promote`. A multi-stage
request ("set up docs and add a contract") → sequence: `init` → `new` → `contract`.

## Worked example

Every command targets the structure in [`examples/nova-superapp/`](../../examples/nova-superapp/)
and the templates in [`templates/product-docs/`](../../templates/product-docs/). All scripts are
tested against that example.
