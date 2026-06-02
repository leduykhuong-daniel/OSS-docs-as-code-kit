---
id: PRD-001
title: <Product / feature name>
status: draft            # draft | in-review | approved | shipped | superseded
owner: <Product Manager name / role>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
traceability:
  upstream:
    - BRD-001-<slug>
    - BRIEF-001-<slug>        # if applicable
  downstream:
    - FR-001-<slug>
    - NFR-001-<slug>
---

# PRD-001: <Product / feature name>

## 1. Overview
> What is this product/feature in 2–3 sentences?

_Example (NovaApp):_ Add an in-app bank-account top-up flow to NovaApp Wallet so users can fund their balance without leaving the app.

## 2. Problem
> Restate the user/business problem (traces to the BRD).

## 3. Goals & non-goals

**Goals**
- <Goal 1>

**Non-goals**
- <Explicitly not doing this now>

## 4. User personas

| Persona | Description | Key need |
|---------|-------------|----------|
| <e.g. Casual Payer> | <who they are> | <what they need> |

## 5. Requirements summary
> High-level list. Each item should resolve into one or more FRs/NFRs.

| Ref | Summary | Type | Links |
|-----|---------|------|-------|
| R1 | <requirement summary> | Functional | FR-001-<slug> |
| R2 | <requirement summary> | Non-functional | NFR-001-<slug> |

## 6. Success metrics

| Metric | Baseline | Target | How measured |
|--------|----------|--------|--------------|
| <metric> | <x> | <y> | <source> |

## 7. Dependencies & assumptions
- <Dependency / assumption>

## 8. Open questions
- <Question>

## 9. Links to requirements
- Functional: `FR-001-<slug>`, `FR-002-<slug>`
- Non-functional: `NFR-001-<slug>`
