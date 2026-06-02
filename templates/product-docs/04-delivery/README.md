# 04 — Delivery

## Role

The delivery layer is where requirements become **executable work and verification**. Epics group related work, user stories are the unit of delivery, and test plans prove the requirements are met. This is the right edge of the traceability chain.

> VI: Tầng triển khai là nơi yêu cầu trở thành công việc thực thi và kiểm thử.

## What goes here

- Epics grouping related stories toward an outcome.
- User stories (the delivery unit) with acceptance criteria.
- Test plans and cases validating FRs/NFRs and stories.

## Naming convention

- Epics: `EPIC-001-short-slug.md` (in `epics/`).
- Stories: `STORY-001-short-slug.md` (in `stories/`).
- Test plans: `TEST-001-short-slug.md` (in `test-plans/`).

## Traceability

- **Upstream:** **FR/NFR** ([`../02-requirements/`](../02-requirements/README.md)), informed by **Design** ([`../03-design/`](../03-design/README.md)).
- **Downstream:** Working software and its **test evidence**; results roll up into [`../traceability/`](../traceability/README.md).

Chain position: `BRD → PRD → FR/NFR → **Epic → User Story → Test**`.

## Sub-folders

- [`epics/`](epics/README.md) — Large bodies of work.
- [`stories/`](stories/README.md) — User stories.
- [`test-plans/`](test-plans/README.md) — Test plans and cases.

## Owner

**Product Manager / Delivery Lead** (epics, stories) and **QA** (test plans).
