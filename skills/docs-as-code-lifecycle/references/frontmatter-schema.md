# Frontmatter schema

Frontmatter is the source of truth for traceability, status, and ownership — `docs-as-code:validate`
reads only these fields, never a side database. This is the contract that `scripts/docs-validate.sh`
enforces; author docs by hand against it or let `docs-as-code:new` pre-fill it.

## Required fields

| Scope | Field | Rule |
|-------|-------|------|
| **Every doc** | `title` | Non-empty string. |
| **Every doc** | `status` | Must be in the allowed set (below). |
| **product-docs artifact** (any `product-docs/**` file except `/traceability/`) | `owner` | Non-empty — a person, role, or team. |
| **product-docs artifact** | `traceability` | A block with `upstream` and/or `downstream` (see below). |

A file under `product-docs/traceability/` (the generated matrix) needs only `title` + `status`.

## Allowed `status` values

The validator accepts a deliberately lenient superset so different artifact types can use their own
lifecycle vocabulary:

```
draft, review, in-review, active, published, deprecated, approved, ready,
accepted, proposed, in-progress, done, maintained, superseded, rejected,
implemented, verified, executing, passed, failed, frozen, cancelled, shipped
```

The canonical promotion path used by `docs-as-code:promote` is the short one:
`draft → review → active → deprecated`. The other values exist so an ADR can be `accepted`, a test
plan `passed`, an epic `done`, etc. — pick the lifecycle that fits the artifact.

## Common conventional fields

Not validated, but present in the templates and expected by the lifecycle tooling:

| Field | Used for | Where |
|-------|----------|-------|
| `id` | Stable artifact ID (`BRD-001-<slug>`, `EPIC-001`, `CONTRACT-<provider>-<api>`) | All artifacts |
| `created` / `updated` | Freshness signals for `docs-as-code:audit` drift checks | All artifacts |
| `version` | Semver of a contract; a new **required** field bumps MAJOR (breaking) | Contracts |
| `provider` / `consumers` | Contract ownership; `consumers` drives CODEOWNERS reviewer assignment | Contracts |
| `supersedes` | Previous version this artifact replaces | Contracts, ADRs |

## The `traceability` block

```yaml
traceability:
  upstream:            # the artifact(s) one tier up that justify this one
    - PRD-001-<slug>
    - FR-001-<slug>
  downstream:          # artifact(s) one tier down (often filled by the chain, not by hand)
    - TEST-001-<slug>
  informed_by:         # optional — design context that shaped it (ADR/ARCH)
    - ADR-001-<slug>
  consumed_by:         # contracts only — who depends on this contract
    - mini-apps/<consumer>/docs/<api>-integration.md
```

`docs-as-code:trace` walks `upstream`/`downstream` to reconstruct each chain
(BRD → PRD → FR/NFR → Contract → Epic → Story → Test) and flags an empty Test cell as an
**unverified requirement** — a gap surfaced on purpose, never silently passed.
