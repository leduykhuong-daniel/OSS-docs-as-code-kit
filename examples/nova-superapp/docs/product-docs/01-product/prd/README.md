# PRD — Product Requirements Documents

## Vai trò

Một PRD (Product Requirements Document — tài liệu yêu cầu sản phẩm) là **đặc tả sản phẩm chính thức**: định nghĩa vấn đề, mục tiêu, persona (chân dung người dùng đại diện) và các yêu cầu tổng hợp. Đây là nguồn để dẫn xuất các yêu cầu functional và non-functional một cách chính xác.

> EN: A PRD is the authoritative product spec from which precise requirements are derived.

## Chứa gì

- [`PRD-001-refunds.md`](PRD-001-refunds.md) — Đặc tả tính năng hoàn tiền (refund) của NovaApp: định nghĩa vấn đề, persona người dùng, yêu cầu bắt buộc trường `reason`, và chỉ số thành công. Cấp nguồn cho [`FR-001`](../../02-requirements/functional/FR-001-refund-reason.md) và [`NFR-001`](../../02-requirements/non-functional/NFR-001-refund-latency.md).

## Truy vết (Upstream/Downstream)

- **Upstream:** **BRD** trong [`../../00-discovery/brd/`](../../00-discovery/brd/README.md).
- **Downstream:** **FR/NFR** trong [`../../02-requirements/`](../../02-requirements/README.md).

Vị trí trong chuỗi: `BRD → **PRD** → FR/NFR → Epic → Story → Test`.

## Template tham chiếu

[`../../../../../../../templates/product-docs/01-product/prd/README.md`](../../../../../../templates/product-docs/01-product/prd/README.md)

## Người sở hữu

**Quản lý Sản phẩm / Product Manager**.
