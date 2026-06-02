# ADR — Architecture Decision Records

## Role

An ADR captures a **single significant architectural decision** — its context, the decision made, its status, and its consequences. ADRs form an immutable, append-only log so future teams understand *why* the system looks the way it does.

> VI: ADR ghi lại một quyết định kiến trúc quan trọng cùng bối cảnh và hệ quả của nó.

## What goes here

- One ADR per decision (e.g. "Use queue-based top-up confirmation").
- Context, decision, status, consequences, and considered alternatives (MADR-style).

## Naming convention

`ADR-001-short-slug.md` — e.g. `ADR-001-novaapp-topup-async-confirmation.md`. ADRs are numbered sequentially and never renumbered.

## Traceability

- **Upstream:** **Architecture** ([`../architecture/`](../architecture/README.md)), **PRD**, and **NFRs**.
- **Downstream:** Constrains **Epics/Stories** in [`../../04-delivery/`](../../04-delivery/README.md). A superseded ADR links forward to the ADR that replaces it.

## Template

[`_TEMPLATE-adr.md`](_TEMPLATE-adr.md)

## Owner

**Tech Lead / Architect** (proposed and reviewed by the engineering team).
