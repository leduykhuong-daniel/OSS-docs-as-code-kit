---
id: TEST-001
title: <Short test plan name>
status: draft            # draft | ready | executing | passed | failed
owner: <QA name / role>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
traceability:
  upstream:
    - STORY-001-<slug>
    - FR-001-<slug>
    - NFR-001-<slug>
---

# TEST-001: <Short test plan name>

## Scope
> What is covered (and what is explicitly not).

_Example (NovaApp):_ Verifies the Wallet bank top-up happy path and key error cases against FR-001 and NFR-001. Excludes the bank-account linking flow (covered by TEST-002).

## Test environment
- <Environment / data / preconditions needed>

## Test cases

| Case ID | Description | Steps | Expected result | Verifies | Result |
|---------|-------------|-------|-----------------|----------|--------|
| TC-01 | Top up from linked account | 1. Open top-up 2. Select account 3. Enter amount 4. Confirm | Balance increases; confirmation shown | FR-001 / STORY-001 | <pass/fail> |
| TC-02 | No linked account | 1. Open top-up with no account | User prompted to link account | FR-001 | <pass/fail> |
| TC-03 | Confirmation latency under load | Run 500 concurrent top-ups | p95 ≤ 800 ms | NFR-001 | <pass/fail> |

## Exit criteria
- [ ] All `must`-priority cases pass.
- [ ] No open critical/blocker defects.
