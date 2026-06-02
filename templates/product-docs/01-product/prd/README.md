# PRD — Product Requirements Documents

## Role

A PRD is the **authoritative product specification**: it defines the product's overview, problem, goals and non-goals, personas, requirement summary, and success metrics. It is the source from which precise functional and non-functional requirements are derived.

> VI: PRD là đặc tả sản phẩm chính thức, là nguồn để dẫn xuất các yêu cầu chức năng và phi chức năng.

## What goes here

- One PRD per product or major feature.
- Overview, problem, goals/non-goals, personas, requirements summary, success metrics, and links to FRs.

## Naming convention

`PRD-001-short-slug.md` — e.g. `PRD-001-novaapp-wallet-topup.md`.

## Traceability

- **Upstream:** **BRD** in [`../../00-discovery/brd/`](../../00-discovery/brd/README.md) and brief in [`../product-brief/`](../product-brief/README.md).
- **Downstream:** Feeds **Functional Requirements** in [`../../02-requirements/functional/`](../../02-requirements/functional/README.md) and **Non-Functional Requirements** in [`../../02-requirements/non-functional/`](../../02-requirements/non-functional/README.md).

Chain position: `BRD → **PRD** → FR/NFR → Epic → User Story → Test`.

## Template

[`_TEMPLATE-prd.md`](_TEMPLATE-prd.md)

## Owner

**Product Manager**.
