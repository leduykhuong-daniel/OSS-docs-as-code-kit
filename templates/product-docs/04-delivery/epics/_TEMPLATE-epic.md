---
id: EPIC-001
title: <Short epic name>
status: draft            # draft | ready | in-progress | done | cancelled
owner: <Product Manager / Delivery Lead name / role>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
traceability:
  upstream:
    - PRD-001-<slug>
    - FR-001-<slug>
  informed_by:
    - ARCH-001-<slug>
    - ADR-001-<slug>
  downstream:
    - STORY-001-<slug>
    - STORY-002-<slug>
---

# EPIC-001: <Short epic name>

## Summary
> One paragraph: what this epic delivers.

_Example (NovaApp):_ Enable end-to-end bank top-up for NovaApp Wallet, from account selection to confirmed balance.

## Goal
> The outcome this epic achieves (tie to a metric where possible).

## Scope
- **In scope:** <included work>
- **Out of scope:** <excluded work>

## Child stories
| Story | Title | Status |
|-------|-------|--------|
| STORY-001-<slug> | <story title> | <status> |
| STORY-002-<slug> | <story title> | <status> |

## Links
- PRD: PRD-001-<slug>
- Requirements: FR-001-<slug>, NFR-001-<slug>
- Design: ARCH-001-<slug>, ADR-001-<slug>

## Definition of done
- [ ] All child stories complete and verified.
- [ ] Linked FR/NFR acceptance criteria met.
