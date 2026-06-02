---
id: FR-001
title: "Refund request phải có field bắt buộc reason"
status: approved          # draft | approved | implemented | verified | deprecated
owner: "BA Payments"
priority: must            # must | should | could | wont
created: "2026-05-20"
updated: "2026-06-02"
traceability:
  upstream:
    - PRD-001-refunds
  informed_by:
    - ADR-001-make-refund-reason-required
    - CONTRACT-payments-refund
  downstream:
    - EPIC-001-refund-compliance
    - STORY-001-booking-pass-refund-reason
    - TEST-001-refund-reason
---

# FR-001: Refund request phải có field bắt buộc `reason`

## Description

> Hệ thống **phải** yêu cầu một field `reason` (lý do hoàn tiền) trong mọi request `POST /refunds`. Request thiếu `reason` bị từ chối, không được xử lý hoàn tiền.

Đây là điều khoản chức năng đứng sau [contract `payments-refund` v2](../../../../contracts/payments-refund.contract.md).

## Actor

- Bất kỳ mini-app nào gọi API hoàn tiền (Booking khi hủy đặt chỗ; Wallet).

## Preconditions

- Request đã được shell cấp token hợp lệ (auth handshake).

## Behavior

1. Consumer gửi `POST /refunds` kèm `order_id`, `amount`, `currency`, `reason`.
2. Provider (Payments) kiểm `reason` có mặt và là chuỗi 1–255 ký tự.
3. Nếu hợp lệ → xử lý hoàn tiền, lưu `reason` cho kiểm toán.
4. Nếu thiếu / sai `reason` → trả `400 Bad Request`, **không** hoàn tiền.

## Acceptance criteria

> Viết theo Given/When/Then. Phải testable.

- **Given** một request hoàn tiền hợp lệ kèm `reason`, **when** gọi `POST /refunds`, **then** hệ thống trả `200` và lưu lý do.
- **Given** một request hoàn tiền **thiếu** `reason`, **when** gọi `POST /refunds`, **then** hệ thống trả `400 Bad Request` và **không** xử lý hoàn tiền.
- [ ] `reason` được lưu kèm bản ghi hoàn tiền (kiểm toán truy được).

## Notes / edge cases

- `reason` rỗng (`""`) coi như thiếu → `400`.
- `reason` > 255 ký tự → `400` (sai kiểu/ràng buộc).

---
**Liên kết:** Contract SSOT [`payments-refund` v2](../../../../contracts/payments-refund.contract.md) · Decision [`ADR-001`](../../03-design/adr/ADR-001-make-refund-reason-required.md) · Test [`TEST-001`](../../04-delivery/test-plans/TEST-001-refund-reason.md)
