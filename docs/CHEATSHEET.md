---
title: Documentation-as-Code — Cheatsheet
status: active
---

# Documentation-as-Code — Cheatsheet

> One-page reference for the `docs-as-code-kit` (v0.4.0). The canonical text source the
> cheatsheet image is rendered from — keep this and the image in sync.

## ① Principle

- Docs live in **Markdown + Git**, change through a **Pull Request**, and are gated by **CI**.
- **Docs + code + (contract) change together — in one PR.**
- **Frontmatter is the source of truth** — traceability, status, and ownership read from YAML.
- **Surface, don't hide** — gaps, drift, and dead links are reported, never silently skipped.

## ② The Golden Thread (traceability)

```
BRD → PRD → FR / NFR → (Contract) → Epic → Story → Test
```

An empty **Test** cell = an **unverified requirement** (a gap surfaced on purpose).

## ③ 13 commands by lifecycle stage (`docs-as-code:*`)

| Stage | Commands |
|-------|----------|
| **Learn** | `learn` · `onboard` |
| **Setup** | `init` · `migrate` |
| **Author** | `new` · `trace` · `contract` |
| **Quality** | `validate` · `audit` |
| **Ship** | `review` · `promote` |
| **Share** | `diagram` · `publish` |

## ④ Status lifecycle

```
draft → review → active → deprecated
```

Don't promote to `active` until the chain has a downstream **Test**.

## ⑤ Four health metrics (target)

| Metric | Target |
|--------|--------|
| **coverage** (valid frontmatter) | 100% |
| **freshness** (active docs untouched) | 0 stale (> 180 days) |
| **contribution** (distinct authors / 90d) | ≥ 2 (bus-factor) |
| **contract-sync** (code ↔ contract) | green |

## ⑥ Five specialist agents

`docs-reviewer` · `traceability-auditor` · `contract-breaking-detector` ·
`migration-planner` · `onboarding-coach`

## ⑦ Contracts (team boundaries)

The **provider owns** the contract; **consumers point at it** and never re-describe the fields.
**Adding a required field is ALWAYS breaking** (MAJOR version + notify consumers).

## ⑧ Track A — 7 lessons

1 Why docs-as-code · 2 Markdown · 3 Architecture & traceability · 3B Contracts ·
4 Git & Pull Requests · 5 Automation & CI · 6 Super-app capstone

## Required frontmatter (quick)

- **Every doc:** `title`, `status`
- **product-docs artifact:** also `owner`, `traceability` (`upstream` / `downstream`)
