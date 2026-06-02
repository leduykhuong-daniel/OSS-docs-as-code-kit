---
title: "Tài liệu cấp super-app NovaApp"
status: published
owner: "Lãnh đạo sản phẩm / BA trưởng"
language: vi
---

# Tài liệu cấp super-app NovaApp

> Thư mục `docs/` ở gốc super-app chứa tài liệu **xuyên mini-app**: chuỗi product-docs của một tính năng chạm nhiều đội, và **ma trận traceability** tổng hợp. Cái gì *riêng* của một mini-app thì sống trong mini-app đó, không để ở đây.

## Cấu trúc

```
docs/
└── product-docs/
    ├── 00-discovery/brd/        BRD — bài toán nghiệp vụ
    ├── 01-product/prd/          PRD — sản phẩm
    ├── 02-requirements/
    │   ├── functional/          FR — yêu cầu chức năng
    │   └── non-functional/      NFR — yêu cầu phi chức năng
    ├── 03-design/adr/           ADR — quyết định kiến trúc
    ├── 04-delivery/
    │   ├── epics/               EPIC
    │   ├── stories/             STORY
    │   └── test-plans/          TEST
    └── traceability/            TRACE-matrix — liên kết tất cả
```

## Golden thread đã điền

Toàn bộ `product-docs/` ở đây đã được **điền cho một tính năng duy nhất**: *"Refund API phải có field bắt buộc `reason`"*. Đây là một chuỗi end-to-end thật, không phải template rỗng. Bắt đầu đọc từ [`BRD-001`](product-docs/00-discovery/brd/BRD-001-refund-compliance.md) hoặc nhảy quanh qua [`TRACE-matrix`](product-docs/traceability/TRACE-matrix.md).

## Thứ tự đọc (downstream)

`BRD-001 → PRD-001 → FR-001 (+NFR-001) → ADR-001 → contract bff-refund v2 → EPIC-001 → STORY-001 → TEST-001`

## Liên hệ contract

Vì tính năng này chạm ranh giới giữa các đội (**BFF** (đội super-app) cung cấp, Booking + Wallet tiêu dùng), sợi chỉ traceability đi *qua* một contract: [`bff-refund`](../contracts/bff-refund.contract.md). Đó là điểm khác biệt so với traceability của một dự án đơn lẻ.
