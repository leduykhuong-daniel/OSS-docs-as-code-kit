# 03 — Design

## Role

The design layer answers **how** the product will be built. It holds solution/system architecture, the decision records (ADRs) that capture significant choices, and the UX flows. Design does not sit on the linear requirement chain — instead it **informs** delivery (epics, stories) and constrains how requirements are satisfied.

> VI: Tầng thiết kế trả lời "làm thế nào" để xây dựng sản phẩm; nó định hướng cho khâu triển khai.

## What goes here

- Architecture documents (context, containers, components).
- Architecture Decision Records (ADRs).
- UX flows, wireframes, and interaction specifications.

## Naming convention

- Architecture: `ARCH-001-short-slug.md` (in `architecture/`).
- ADRs: `ADR-001-short-slug.md` (in `adr/`).
- UX: `UX-001-short-slug.md` (in `ux/`).

## Traceability

- **Upstream:** **PRD** ([`../01-product/prd/`](../01-product/prd/README.md)) and **NFRs** ([`../02-requirements/non-functional/`](../02-requirements/non-functional/README.md)).
- **Downstream:** Informs **Epics/Stories** in [`../04-delivery/`](../04-delivery/README.md). (Cross-cutting — not a linear chain node.)

## Sub-folders

- [`architecture/`](architecture/README.md) — System/solution architecture.
- [`adr/`](adr/README.md) — Architecture Decision Records.
- [`ux/`](ux/README.md) — UX flows and interaction specs.

## Owner

**Tech Lead / Architect** (architecture, ADRs) and **UX Designer** (ux).
