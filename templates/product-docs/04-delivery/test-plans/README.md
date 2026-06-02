# Test Plans

## Role

A test plan defines **how requirements and stories are verified**. It states the scope of testing, enumerates test cases, and links each case back to the FR/NFR or story it validates — closing the traceability loop from business need to proven behavior.

> VI: Test plan định nghĩa cách kiểm chứng yêu cầu và story, khép kín vòng truy vết.

## What goes here

- One test plan per epic, story cluster, or release.
- Scope, a test-case table, and links to the FR/NFR/story being verified.

## Naming convention

`TEST-001-short-slug.md` — e.g. `TEST-001-novaapp-wallet-topup.md`.

## Traceability

- **Upstream:** **User Stories** ([`../stories/`](../stories/README.md)) and **FR/NFR** ([`../../02-requirements/`](../../02-requirements/README.md)).
- **Downstream:** Test evidence/results, rolled up into [`../../traceability/`](../../traceability/README.md).

## Template

[`_TEMPLATE-test-plan.md`](_TEMPLATE-test-plan.md)

## Owner

**QA**.
