---
title: "Payments mini-app — tài liệu"
status: published
owner: "@team-payments"
language: vi
---

# Payments mini-app

> Mini-app **Payments** *(thanh toán / QR)* xử lý giao dịch thu tiền và đối soát. Từ v2, API hoàn tiền *(refund)* được **BFF (đội super-app)** cung cấp dùng chung — contract refund không còn thuộc mini-app này.

## Vai trò

| Năng lực | Mô tả |
|----------|-------|
| Thu tiền | Xử lý thanh toán đơn hàng (QR, chuyển khoản) |
| Đối soát | Ghi nhận giao dịch cho kiểm toán |

> **Lưu ý về hoàn tiền:** API `POST /refunds` đã chuyển về **BFF** để các mini-app khác (Booking, Wallet) dùng chung. Xem [`bff/docs/refund-api.md`](../../../bff/docs/refund-api.md) và contract [`bff-refund`](../../../contracts/bff-refund.contract.md).

## Tài liệu

- Chuỗi product-docs của tính năng refund-reason: xem [`docs/product-docs/`](../../../docs/product-docs/) ở cấp super-app (golden thread).

## Liên kết golden thread

`BRD-001 → PRD-001 → FR-001 → ADR-001 → contract bff-refund v2 → EPIC-001 → STORY-001 → TEST-001`
