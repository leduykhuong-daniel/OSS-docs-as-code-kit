# Traceability

## Role

This folder holds the **single end-to-end map** linking every layer of the product-docs architecture. The traceability matrix lets anyone follow a thread from a business need (BRD) all the way to the test that proves it shipped — and spot orphans (requirements with no test, stories with no requirement).

> VI: Thư mục này chứa bản đồ truy vết đầu-cuối liên kết mọi tầng tài liệu.

## What goes here

- The traceability matrix mapping `BRD → PRD → FR → NFR → Epic → Story → Test`.
- Optionally, coverage/gap reports derived from the matrix.

## Naming convention

`TRACE-matrix.md` for the master matrix, or `TRACE-<scope>.md` for a scoped view — e.g. `TRACE-novaapp-wallet.md`.

## Traceability

- **Upstream:** Every artifact across `00-discovery` → `04-delivery`.
- **Downstream:** Coverage insight for stakeholders, audits, and release sign-off. This folder *consumes* links; it does not feed a further stage.

## Template

[`_TEMPLATE-traceability-matrix.md`](_TEMPLATE-traceability-matrix.md)

## Owner

**Business Analyst** (maintained collaboratively with Product Manager and QA).
