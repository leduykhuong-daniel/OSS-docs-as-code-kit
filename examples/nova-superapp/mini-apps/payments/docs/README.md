---
title: "Payments mini-app — tài liệu"
status: published
owner: "@team-payments"
language: vi
---

# Payments mini-app

> Mini-app **Payments** *(thanh toán)* xử lý giao dịch, thu tiền và **hoàn tiền (refund)** cho toàn NovaApp. Trong golden thread của repo, Payments là **provider** của contract hoàn tiền.

## Vai trò

| Năng lực | Mô tả |
|----------|-------|
| Thu tiền | Xử lý thanh toán đơn hàng |
| **Hoàn tiền** | Cung cấp API `POST /refunds` cho mini-app khác (Booking, Wallet) |
| Đối soát | Ghi nhận giao dịch cho kiểm toán |

## Provider của contract refund

Payments **sở hữu** contract [`payments-refund`](../../../contracts/payments-refund.contract.md). Đội Payments định nghĩa và tiến hóa contract này; khi đổi, các consumer (Booking, Wallet) được gán review tự động.

## Tài liệu

- [`refund-api.md`](refund-api.md) — tài liệu API hoàn tiền (trỏ tới contract SSOT).
- Chuỗi product-docs của tính năng refund-reason: xem [`docs/product-docs/`](../../../docs/product-docs/) ở cấp super-app (golden thread).

## Liên kết golden thread

`BRD-001 → PRD-001 → FR-001 → ADR-001 → contract payments-refund v2 → EPIC-001 → STORY-001 → TEST-001`
