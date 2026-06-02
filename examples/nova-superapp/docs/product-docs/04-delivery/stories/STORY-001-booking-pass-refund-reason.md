---
id: STORY-001
title: "Booking gửi field reason khi gọi refund"
status: in-progress       # draft | ready | in-progress | in-review | done
owner: "Delivery Lead (Booking)"
points: 3
created: "2026-05-26"
updated: "2026-06-02"
traceability:
  upstream:
    - EPIC-001-refund-compliance
    - FR-001-refund-reason
  informed_by:
    - CONTRACT-payments-refund
  downstream:
    - TEST-001-refund-reason
---

# STORY-001: Booking gửi field `reason` khi gọi refund

## Story

> **As a** Booking engineer, **I want** the refund call to include `reason`, **so that** refunds comply (mọi lệnh hoàn tiền tuân thủ quy định mới).

Đây đúng là vai của "Minh" ở Lesson 1 — nhưng lần này Booking *biết trước* nhờ được gán review trên PR đổi contract.

## Acceptance criteria

> Viết theo Given/When/Then. Mỗi tiêu chí phải testable.

1. **Given** một lệnh hủy đặt chỗ đủ điều kiện hoàn tiền, **when** Booking gọi `POST /refunds`, **then** request chứa field `reason` lấy từ ngữ cảnh hủy.
2. **Given** contract v2 đang hiệu lực, **when** Booking gửi request **thiếu** `reason`, **then** Booking nhận `400` và **hiển thị lỗi** cho người dùng (không nuốt im lặng).
3. **Given** hoàn tiền thành công, **when** Payments trả `200`, **then** Booking xác nhận đã hoàn cho người dùng.

## Out of scope

- Cho người dùng tự nhập lý do tùy ý (giai đoạn này Booking tự sinh lý do từ ngữ cảnh hủy).
- Migration của Wallet (story riêng).

## Links

- Epic: [`EPIC-001`](../epics/EPIC-001-refund-compliance.md)
- Requirement: [`FR-001`](../../02-requirements/functional/FR-001-refund-reason.md)
- Contract (SSOT): [`payments-refund` v2](../../../../contracts/payments-refund.contract.md)
- Tài liệu tích hợp consumer: [`booking/docs/refund-integration.md`](../../../../mini-apps/booking/docs/refund-integration.md)
- Test: [`TEST-001`](../test-plans/TEST-001-refund-reason.md)
