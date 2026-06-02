---
title: "BFF — Refund API (tài liệu provider)"
status: published
owner: "@team-super-app"
language: vi
traceability:
  contract: CONTRACT-bff-refund
  upstream:
    - FR-001-refund-reason
---

# BFF — Refund API (provider)

> Tài liệu này là **hướng dẫn dành cho consumer** muốn gọi API hoàn tiền của BFF. **Định nghĩa field chuẩn xác nằm ở contract**, không lặp lại ở đây để tránh lệch (drift): [`../../contracts/bff-refund.contract.md`](../../contracts/bff-refund.contract.md) — **version 2.0.0**.

## Tóm tắt

`POST /refunds` — tạo một yêu cầu hoàn tiền. Kể từ **v2** (2026-06-02), request **bắt buộc có field `reason`** để tuân thủ quy định mới về lưu lý do hoàn tiền.

API này do **BFF (đội super-app)** cung cấp và dùng chung cho tất cả mini-app (Booking, Wallet). Consumer **không** gọi thẳng vào từng mini-app thanh toán — gọi qua BFF để shell kiểm soát được luồng.

## Field bắt buộc (tham chiếu, không phải SSOT)

Để tiện đọc nhanh, các field gồm: `order_id`, `amount`, `currency`, và `reason` (**bắt buộc từ v2**). **Bảng đầy đủ + kiểu dữ liệu + ràng buộc là ở [contract](../../contracts/bff-refund.contract.md#request--các-trường).** Nếu tài liệu này và contract khác nhau, **contract thắng**.

## Ví dụ gọi (provider khuyến nghị)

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

## Hành vi khi thiếu `reason`

Theo contract v2, request **thiếu `reason`** sẽ bị từ chối:

```json
HTTP 400
{ "error": "missing_required_field", "field": "reason" }
```

Đây là điểm thực thi (enforcement) phía provider của [`FR-001`](../../docs/product-docs/02-requirements/functional/FR-001-refund-reason.md) và được kiểm tự động bởi [`TEST-001`](../../docs/product-docs/04-delivery/test-plans/TEST-001-refund-reason.md).

## Cho consumer

- Booking: hướng dẫn tích hợp ở [`mini-apps/booking/docs/refund-integration.md`](../../mini-apps/booking/docs/refund-integration.md).
- Wallet: tuân theo cùng contract; thêm `reason` trước hạn migration `2026-07-01`.

## Liên kết

- Contract (SSOT): [`bff-refund` v2](../../contracts/bff-refund.contract.md)
- Yêu cầu nguồn: [`FR-001`](../../docs/product-docs/02-requirements/functional/FR-001-refund-reason.md)
- Quyết định thiết kế: [`ADR-001`](../../docs/product-docs/03-design/adr/ADR-001-make-refund-reason-required.md)
