---
id: TRACE-matrix
title: <Scope> Traceability Matrix
status: draft            # draft | maintained | frozen
owner: <Business Analyst name / role>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
---

# Traceability Matrix — <Scope>

Each row threads a single requirement from business need to test. Leave a cell blank only when intentionally not applicable (and note why under "Gaps").

| BRD | PRD | FR | NFR | Epic | Story | Test |
|-----|-----|----|-----|------|-------|------|
| BRD-001-wallet-topup | PRD-001-wallet-topup | FR-001-topup-bank | NFR-001-topup-latency | EPIC-001-wallet-topup | STORY-001-select-bank-account | TEST-001-wallet-topup |
| BRD-001-wallet-topup | PRD-001-wallet-topup | FR-002-topup-confirm | NFR-001-topup-latency | EPIC-001-wallet-topup | STORY-002-confirm-topup | TEST-001-wallet-topup |
| BRD-002-rewards-tier | PRD-002-rewards-tier | FR-010-tier-upgrade | NFR-005-tier-calc-perf | EPIC-005-rewards-tier | STORY-020-show-tier-progress | TEST-008-rewards-tier |

> All identifiers above are illustrative and reference the fictional **NovaApp** super-app (Payments, Booking, Wallet, Rewards).

## Coverage notes / gaps
- <Requirement with no test yet, or story with no requirement — flag here.>

## How to read this matrix
- **Rows** = one requirement thread end to end.
- A blank **Test** cell = unverified requirement (a gap).
- A **Story** with no upstream **FR** = scope creep (needs a requirement).
