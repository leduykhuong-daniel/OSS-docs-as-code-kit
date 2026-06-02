---
title: "Booking — tích hợp Refund của BFF (consumer)"
status: published
owner: "@team-booking"
language: vi
traceability:
  contract: CONTRACT-bff-refund
  informed_by:
    - CONTRACT-bff-refund
  upstream:
    - STORY-001-booking-pass-refund-reason
---

# Booking — tích hợp Refund (consumer)

> Tài liệu này cho biết đội Booking gọi API hoàn tiền của BFF thế nào. Nguồn chuẩn của hình dạng request là **contract**, không phải file này: [`../../../contracts/bff-refund.contract.md`](../../../contracts/bff-refund.contract.md) — **version 2.0.0**.

## Bối cảnh

Khi người dùng hủy đặt chỗ trong thời hạn miễn phí, Booking phải hoàn tiền cho họ bằng cách gọi `POST /refunds` của **BFF (đội super-app)**. API này đặt ở BFF vì hoàn tiền là nghiệp vụ dùng chung — Booking không gọi trực tiếp vào mini-app Payments.

## ⚠️ Thay đổi quan trọng — contract v2 thêm `reason` bắt buộc

Trước đây (contract v1) Booking gọi `/refunds` chỉ với `order_id`, `amount`, `currency`. **Từ v2 (hạn `2026-07-01`), request bắt buộc có `reason`.** Nếu thiếu, BFF trả `400` và **không** hoàn tiền.

Đây đúng là sự cố Minh của Lesson 1. Lần này Booking *biết trước* vì đội Booking được gán review trên PR đổi contract (qua `CODEOWNERS`).

## Cách gọi đúng (v2)

Booking phải truyền `reason` lấy từ ngữ cảnh hủy (ví dụ "Khách hủy trong thời hạn miễn phí"):

```json
POST /refunds
Authorization: Bearer <token-shell-cấp>
{
  "order_id": "ord_8842",
  "amount": 250000,
  "currency": "VND",
  "reason": "Khách hủy đặt phòng trong thời hạn miễn phí"
}
```

Field `reason` ánh xạ trực tiếp tới [`FR-001`](../../../docs/product-docs/02-requirements/functional/FR-001-refund-reason.md). Đừng tự bịa danh sách field — luôn đối chiếu [contract](../../../contracts/bff-refund.contract.md#request--các-trường); **nếu file này lệch contract, contract thắng.**

## Xử lý lỗi (theo contract)

| Mã | Booking phải làm |
|----|------------------|
| `400` | Hiển thị lỗi cho người dùng, **không** nuốt im lặng (đúng cái bẫy đã hại Booking ở Lesson 1) |
| `409` | Báo "đã hoàn", không thử lại |

## Trạng thái migration

- [x] Đã đọc contract v2, xác nhận Booking gọi `/refunds` ở luồng hủy.
- [ ] Thêm `reason` vào code Booking — theo dõi qua [`STORY-001`](../../../docs/product-docs/04-delivery/stories/STORY-001-booking-pass-refund-reason.md), hoàn tất trước `2026-07-01`.

## Liên kết

- Contract (SSOT): [`bff-refund` v2](../../../contracts/bff-refund.contract.md)
- Tài liệu provider: [`bff/docs/refund-api.md`](../../../bff/docs/refund-api.md)
- Story migration: [`STORY-001`](../../../docs/product-docs/04-delivery/stories/STORY-001-booking-pass-refund-reason.md)
