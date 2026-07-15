# 00-discovery — Khám phá nhu cầu

## Vai trò

Tầng khám phá của NovaApp ghi nhận **lý do** các tính năng nên tồn tại trước khi cam kết bất kỳ giải pháp nào. Mọi tài liệu downstream (PRD, yêu cầu, bàn giao) đều phải truy vết (traceability — lần theo nguồn gốc) ngược về đây.

> EN: The discovery layer captures *why* before any solution is committed.

## Chứa gì

- BRD mô tả vấn đề và mục tiêu kinh doanh.
- Thư mục con `brd/` — chứa [`BRD-001-refund-compliance.md`](brd/BRD-001-refund-compliance.md) là mỏ neo của chuỗi truy vết ví dụ NovaApp.

## Truy vết (Upstream/Downstream)

- **Upstream:** Chiến lược kinh doanh, yêu cầu từ bên liên quan.
- **Downstream:** Cấp nguồn cho **PRD** ([`../01-product/prd/`](../01-product/prd/README.md)).

## Thư mục con

- [`brd/`](brd/README.md) — Business Requirements Documents.

## Template tham chiếu

[`../../../../../templates/product-docs/00-discovery/README.md`](../../../../../templates/product-docs/00-discovery/README.md)

## Người sở hữu

**Chuyên viên Phân tích Nghiệp vụ / Business Analyst**.
