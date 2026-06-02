# Non-Functional Requirements (NFR)

## Role

Non-functional requirements describe **quality attributes** the system must meet — performance, security, scalability, availability, and similar "-ilities". Each NFR pairs a measurable metric with a target and a rationale so it can be verified, not just asserted.

> VI: Yêu cầu phi chức năng mô tả thuộc tính chất lượng như hiệu năng, bảo mật, khả năng mở rộng.

## What goes here

- One file per non-functional requirement.
- Category, the metric, its target, and the rationale.

## Naming convention

`NFR-001-short-slug.md` — e.g. `NFR-001-novaapp-topup-latency.md`.

## Traceability

- **Upstream:** **PRD** in [`../../01-product/prd/`](../../01-product/prd/README.md); often informed by **Architecture / ADRs** in [`../../03-design/`](../../03-design/README.md).
- **Downstream:** Constrains **Epics/Stories** in [`../../04-delivery/`](../../04-delivery/README.md) and is validated by **Test Plans** in [`../../04-delivery/test-plans/`](../../04-delivery/test-plans/README.md).

## Template

[`_TEMPLATE-nfr.md`](_TEMPLATE-nfr.md)

## Owner

**Tech Lead / Architect**.
