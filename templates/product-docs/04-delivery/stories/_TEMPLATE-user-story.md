---
id: STORY-001
title: <Short story name>
status: draft            # draft | ready | in-progress | in-review | done
owner: <Product Manager / Delivery Lead name / role>
points: <estimate>       # e.g. 3
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
traceability:
  upstream:
    - EPIC-001-<slug>
    - FR-001-<slug>
  informed_by:
    - UX-001-<slug>
  downstream:
    - TEST-001-<slug>
---

# STORY-001: <Short story name>

## Story

> **As a** \<role>, **I want** \<goal>, **so that** \<benefit>.

_Example (NovaApp):_ As a Wallet user, I want to select a linked bank account when topping up, so that I can fund my balance without re-entering bank details.

## Acceptance criteria

> Written as Given/When/Then. Each criterion must be testable.

1. **Given** a user with ≥1 linked bank account, **when** they open the top-up screen, **then** their linked accounts are listed for selection.
2. **Given** a user with no linked account, **when** they open the top-up screen, **then** they are prompted to link an account first.
3. **Given** <context>, **when** <action>, **then** <expected outcome>.

## Out of scope
- <What this story explicitly does not cover>

## Links
- Epic: EPIC-001-<slug>
- Requirement: FR-001-<slug>
- UX: UX-001-<slug>
- Test: TEST-001-<slug>
