---
name: docs-as-code-lifecycle
description: Use when operating a Documentation-as-Code lifecycle — scaffolding product docs, authoring BRD/PRD/FR/NFR/ADR/Epic/Story/Test artifacts, building a traceability matrix, managing inter-team API contracts, validating frontmatter/links, detecting documentation drift, preparing a docs pull request, promoting a doc's status, or measuring docs coverage. Routes to the /docs-* commands.
---

# Docs-as-Code Lifecycle

This skill operationalizes the Track A curriculum: each command automates **one stage** of the
docs-as-code lifecycle. The commands are **thin wrappers** — the runnable logic lives in
`scripts/` so every check also runs locally in one `bash` command (Lesson 5), and Cursor/Codex
can reuse the same scripts via `AGENTS.md` without re-implementing anything.

## Lifecycle → command map

| Stage | Command | What it does | Lesson |
|-------|---------|--------------|--------|
| **Init** | `/docs-init` | Scaffold the `product-docs/` structure into a repo | 3 |
| **Author** | `/docs-new <type> <slug>` | Create an artifact from its template, frontmatter pre-filled, upstream auto-linked | 2, 3 |
| **Trace** | `/docs-trace` | Build/verify the traceability matrix; surface gaps, dead links, orphans | 3 |
| **Contract** | `/docs-contract-new <provider> <api>` | Create a versioned inter-team API contract (SSOT) | 6 |
| **Contract** | `/docs-contract-bump <contract>` | Version a contract: breaking → major + deprecate + notify consumers | 6 |
| **Quality** | `/docs-validate` | Frontmatter + Markdown lint + link check (CI-ready, exits non-zero) | 5 |
| **Quality** | `/docs-drift` | Detect doc drift: stale-vs-code, status mismatch, contract↔code mismatch | 1, 5 |
| **Workflow** | `/docs-review-prep` | "docs + code + contract in one PR" checklist + assign consumer reviewers | 4 |
| **Lifecycle** | `/docs-promote <artifact>` | Transition status draft → review → active/deprecated, bump date, log | 5 |
| **Maintain** | `/docs-coverage` | Four metrics: coverage / freshness / contribution / contract-sync | 5, 6 |

## Principles

- **Thin wrapper.** Commands orchestrate; the logic lives in `scripts/` and is runnable
  locally (`bash scripts/docs-*.sh`). A check you cannot run at your terminal is not done.
- **Frontmatter is the source of truth.** Traceability, status, and ownership are all read
  from YAML frontmatter — never from a side database.
- **Surface, don't hide.** Gaps, drift, and broken links are reported, never silently skipped.
  A missing Test cell is a coverage hole shown on purpose.
- **Cross-tool by design.** Claude Code first. `AGENTS.md` exposes the same `scripts/` to
  Cursor/Codex (added in P4) so there is one implementation, three front-ends.

## How to route

When the user describes intent, map it to the command above and invoke it. If the user names a
command directly (`/docs-trace`), run it. If the request spans several stages ("set up docs from
scratch and add a contract"), sequence the commands (`/docs-init` → `/docs-new` → `/docs-contract-new`).

## Progressive disclosure

Per-command detail and the `scripts/` contracts (inputs, outputs, exit codes) live in
`references/` — added in **P2** together with the scripts. In **P1** the command files are the
specification the scripts will implement.

## Worked example

Every command targets the structure shown in [`examples/nova-superapp/`](../../examples/nova-superapp/)
and the templates in [`templates/product-docs/`](../../templates/product-docs/).
