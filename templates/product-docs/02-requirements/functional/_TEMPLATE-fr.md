---
id: FR-001
title: <Short functional requirement name>
status: draft            # draft | approved | implemented | verified | deprecated
owner: <Business Analyst name / role>
priority: must           # must | should | could | wont
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
traceability:
  upstream:
    - PRD-001-<slug>
  downstream:
    - STORY-001-<slug>
    - TEST-001-<slug>
---

# FR-001: <Short functional requirement name>

## Description
> A single, clear statement of the behavior required.

_Example (NovaApp):_ The system shall allow a verified NovaApp Wallet user to top up their balance from a previously linked bank account.

## Actor
- <Who triggers / experiences this behavior, e.g. "Verified Wallet user">

## Preconditions
- <Condition that must hold before the behavior, e.g. "User has at least one linked bank account">

## Behavior
> Step-by-step expected behavior.

1. <Step>
2. <Step>

## Acceptance criteria
> Written as Given/When/Then or as a checklist. Must be testable.

- **Given** <context> **when** <action> **then** <expected outcome>.
- [ ] <Additional verifiable criterion>

## Notes / edge cases
- <Edge case or error handling note>
