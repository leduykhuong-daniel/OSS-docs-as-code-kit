# 00 — Discovery

## Role

The discovery layer captures **why** a product or feature should exist before any solution is committed. It holds the raw business needs and the user/market research that justifies investment. Nothing downstream (PRD, requirements, delivery) should exist without a discovery artifact tracing back to it.

> VI: Tầng khám phá ghi nhận **lý do** một sản phẩm cần tồn tại trước khi quyết định giải pháp.

## What goes here

- Business Requirements Documents (BRDs) describing the problem and business goals.
- User research, market scans, and competitor analysis.
- Problem statements, opportunity framing, and discovery notes.

## Naming convention

- BRDs: `BRD-001-short-slug.md` (in `brd/`).
- Research: `RESEARCH-001-short-slug.md` (in `research/`).

## Traceability

- **Upstream:** Business strategy, stakeholder asks, market signals (typically outside this repo).
- **Downstream:** Feeds the **PRD** (`01-product/prd/`). Research feeds BRDs.

Chain position: this is the **origin** of `BRD → PRD → FR/NFR → Epic → User Story → Test`.

## Sub-folders

- [`brd/`](brd/README.md) — Business Requirements Documents.
- [`research/`](research/README.md) — Supporting user/market research.

## Owner

**Business Analyst** (with input from Product Manager and business stakeholders).
