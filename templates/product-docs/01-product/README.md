# 01 — Product

## Role

The product layer translates **why** (discovery) into **what** we will build. It frames the product with a brief, specifies it with a PRD, and sequences it with a roadmap. It is the bridge between business intent and concrete requirements.

> VI: Tầng sản phẩm chuyển từ "tại sao" (khám phá) sang "cái gì" chúng ta sẽ xây dựng.

## What goes here

- Product briefs (lightweight framing).
- Product Requirements Documents (PRDs).
- Roadmaps sequencing delivery over time.

## Naming convention

- Briefs: `BRIEF-001-short-slug.md` (in `product-brief/`).
- PRDs: `PRD-001-short-slug.md` (in `prd/`).
- Roadmaps: `ROADMAP-2026-Q1.md` or `ROADMAP-novaapp-wallet.md` (in `roadmap/`).

## Traceability

- **Upstream:** **BRDs** in [`../00-discovery/brd/`](../00-discovery/brd/README.md).
- **Downstream:** Feeds **Functional** and **Non-Functional** requirements in [`../02-requirements/`](../02-requirements/README.md).

Chain position: `BRD → **PRD** → FR/NFR → Epic → User Story → Test`.

## Sub-folders

- [`product-brief/`](product-brief/README.md) — One-page product framing.
- [`prd/`](prd/README.md) — Full product specifications.
- [`roadmap/`](roadmap/README.md) — Time-phased delivery view.

## Owner

**Product Manager**.
