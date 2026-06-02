---
id: BRD-001
title: <Short business initiative name>
status: draft            # draft | in-review | approved | superseded
owner: <Business Analyst name / role>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
stakeholders:
  - <Sponsor role>
  - <Business owner role>
traceability:
  upstream:
    - <Strategy doc / OKR / stakeholder request>
    - RESEARCH-001-<slug>      # if applicable
  downstream:
    - PRD-001-<slug>           # filled when a PRD is created
---

# BRD-001: <Short business initiative name>

## 1. Business problem

> Describe the problem in business terms. What pain, opportunity, or risk are we addressing? Avoid solutions here.

_Example (NovaApp):_ NovaApp Wallet users cannot top up balance from a linked bank account, forcing them to leave the app to add funds. This causes drop-off before Payments and Rewards transactions.

## 2. Goals

- <Business goal 1 — measurable where possible>
- <Business goal 2>

## 3. Scope

**In scope**
- <Capability / area included>

**Out of scope**
- <Explicitly excluded item>

## 4. Stakeholders

| Stakeholder | Role | Interest |
|-------------|------|----------|
| <name/role> | Sponsor | <why they care> |
| <name/role> | Business owner | <why they care> |

## 5. Success metrics

| Metric | Baseline | Target | How measured |
|--------|----------|--------|--------------|
| <e.g. top-up conversion rate> | <x%> | <y%> | <source> |

## 6. Constraints & assumptions

- **Constraints:** <budget, timeline, regulatory, platform>
- **Assumptions:** <what we believe to be true>

## 7. Open questions

- <Question to resolve before / during PRD>
