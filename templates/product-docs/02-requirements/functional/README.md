# Functional Requirements (FR)

## Role

Functional requirements describe **specific behavior the system must exhibit** — the actor, preconditions, the behavior itself, and the acceptance criteria that prove it. Each FR is atomic and testable, derived directly from a PRD requirement.

> VI: Yêu cầu chức năng mô tả hành vi cụ thể mà hệ thống phải thực hiện.

## What goes here

- One file per functional requirement (or a tight cluster of closely related ones).
- Actor, preconditions, behavior, acceptance criteria, and the upstream PRD link.

## Naming convention

`FR-001-short-slug.md` — e.g. `FR-001-novaapp-wallet-topup-bank.md`.

## Traceability

- **Upstream:** **PRD** in [`../../01-product/prd/`](../../01-product/prd/README.md).
- **Downstream:** Realized by **Epics/User Stories** in [`../../04-delivery/`](../../04-delivery/README.md) and verified by **Test Plans** in [`../../04-delivery/test-plans/`](../../04-delivery/test-plans/README.md).

## Template

[`_TEMPLATE-fr.md`](_TEMPLATE-fr.md)

## Owner

**Business Analyst**.
