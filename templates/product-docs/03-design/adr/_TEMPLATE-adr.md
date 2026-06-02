---
id: ADR-001
title: <Short decision title>
status: proposed         # proposed | accepted | rejected | deprecated | superseded
owner: <Tech Lead / Architect name / role>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
traceability:
  upstream:
    - ARCH-001-<slug>
    - NFR-001-<slug>          # if the decision is driven by an NFR
  supersedes: []              # e.g. [ADR-000-<slug>]
  superseded_by: null         # e.g. ADR-002-<slug>
---

# ADR-001: <Short decision title>

## Status
> proposed | accepted | rejected | deprecated | superseded — with date.

_Example:_ Accepted (2026-06-02).

## Context
> What is the situation, problem, or force that requires a decision? Keep it factual.

_Example (NovaApp):_ Wallet top-up depends on a bank gateway with variable latency (NFR-001 requires p95 ≤ 800 ms). A synchronous call risks breaching the target during peak.

## Decision
> The decision, stated in active voice: "We will …".

_Example:_ We will confirm top-ups asynchronously via a message queue and notify the client on settlement.

## Consequences
> The results of the decision — both positive and negative.

- **Positive:** <benefit>
- **Negative:** <cost / trade-off>
- **Neutral:** <follow-on work>

## Alternatives considered
| Alternative | Why not chosen |
|-------------|----------------|
| <Option A> | <reason> |
| <Option B> | <reason> |
