# 02 — Requirements

## Role

The requirements layer turns the PRD into **precise, verifiable requirements**. It separates *what the system must do* (functional) from *how well it must do it* (non-functional). These requirements are the contract that delivery and testing are measured against.

> VI: Tầng yêu cầu biến PRD thành các yêu cầu chính xác, có thể kiểm chứng.

## What goes here

- Functional Requirements (FRs) — observable system behavior.
- Non-Functional Requirements (NFRs) — performance, security, scalability, availability, and other quality attributes.

## Naming convention

- Functional: `FR-001-short-slug.md` (in `functional/`).
- Non-functional: `NFR-001-short-slug.md` (in `non-functional/`).

## Traceability

- **Upstream:** **PRD** in [`../01-product/prd/`](../01-product/prd/README.md).
- **Downstream:** Feeds **Epics** and **User Stories** in [`../04-delivery/`](../04-delivery/README.md), and **Test Plans** that verify them. Design (`../03-design/`) constrains how requirements are met.

Chain position: `BRD → PRD → **FR/NFR** → Epic → User Story → Test`.

## Sub-folders

- [`functional/`](functional/README.md) — Functional Requirements.
- [`non-functional/`](non-functional/README.md) — Non-Functional Requirements.

## Owner

**Business Analyst** (functional) and **Tech Lead / Architect** (non-functional).
