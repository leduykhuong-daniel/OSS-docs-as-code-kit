# Architecture

## Role

This folder holds **system and solution architecture** documents — the structural view of how components fit together to satisfy the PRD and NFRs. It explains the moving parts, their interactions, and the key constraints, so delivery teams build the right thing the right way.

> VI: Thư mục này chứa tài liệu kiến trúc hệ thống — cách các thành phần kết nối để đáp ứng yêu cầu.

## What goes here

- Architecture overviews and C4-style context/container/component views.
- Integration and data-flow diagrams.
- Technology choices and key structural constraints.

## Naming convention

`ARCH-001-short-slug.md` — e.g. `ARCH-001-novaapp-wallet-topup.md`.

## Traceability

- **Upstream:** **PRD** ([`../../01-product/prd/`](../../01-product/prd/README.md)) and **NFRs** ([`../../02-requirements/non-functional/`](../../02-requirements/non-functional/README.md)).
- **Downstream:** Informs **ADRs** ([`../adr/`](../adr/README.md)) and **Epics/Stories** in [`../../04-delivery/`](../../04-delivery/README.md).

## Template

No template — architecture docs vary widely. Use frontmatter (`id`, `title`, `status`, `owner`, `date`) and prefer diagrams (Mermaid / C4) with short narrative.

## Owner

**Tech Lead / Architect**.
