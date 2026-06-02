---
id: TEST-001
title: "Refund reason — kiểm field bắt buộc + latency"
status: ready             # draft | ready | executing | passed | failed
owner: "QA (Payments)"
created: "2026-05-28"
updated: "2026-06-02"
traceability:
  upstream:
    - STORY-001-booking-pass-refund-reason
    - FR-001-refund-reason
    - NFR-001-refund-latency
  informed_by:
    - CONTRACT-payments-refund
---

# TEST-001: Refund reason — kiểm field bắt buộc + latency

## Scope

> Xác minh API hoàn tiền (contract [`payments-refund` v2](../../../../contracts/payments-refund.contract.md)) thực thi đúng field `reason` bắt buộc theo [`FR-001`](../../02-requirements/functional/FR-001-refund-reason.md), và giữ ngưỡng latency theo [`NFR-001`](../../02-requirements/non-functional/NFR-001-refund-latency.md). **Bao gồm một contract test** chạy được trong CI ([`validate.yml`](../../../../.github/workflows/validate.yml)).

## Test environment

- Môi trường staging Payments với contract v2 đã deploy.
- Token hợp lệ do shell cấp (auth handshake).
- Công cụ tải: k6 cho case latency.

## Test cases

| Case ID | Description | Steps | Expected result | Verifies | Result |
|---------|-------------|-------|-----------------|----------|--------|
| TC-01 | Hoàn tiền **có** `reason` | `POST /refunds` với `order_id`, `amount`, `currency`, `reason` hợp lệ | `200`, refund `processing`, `reason` được lưu | FR-001 / STORY-001 | pending |
| TC-02 | Hoàn tiền **thiếu** `reason` | `POST /refunds` **bỏ** field `reason` | `400 Bad Request`, body `field: "reason"`, **không** xử lý hoàn tiền | FR-001 / STORY-001 | pending |
| TC-03 | Latency dưới tải | Chạy 300 `POST /refunds` đồng thời (đều có `reason`) | p95 ≤ 800 ms | NFR-001 | pending |
| TC-04 | `reason` rỗng | `POST /refunds` với `reason: ""` | `400` (rỗng coi như thiếu) | FR-001 | pending |

## Given/When/Then chính (case golden thread)

> **Given** một request hoàn tiền hợp lệ,
> **When** request **thiếu** field `reason`,
> **Then** API trả `400` và **không** hoàn tiền.
>
> **Given** cùng request đó **kèm** `reason` hợp lệ,
> **When** gọi `POST /refunds`,
> **Then** API trả `200` và lưu lý do.

Đây là phiên bản tự động của câu hỏi mà đáng lẽ đội Payments phải tự hỏi ở Lesson 1: *"code có thật sự từ chối request thiếu `reason` không?"*. Nếu code và contract lệch, TC-02 đỏ → CI chặn merge.

## Exit criteria

- [ ] Mọi case `must` (TC-01, TC-02) pass.
- [ ] TC-03 đạt p95 ≤ 800 ms.
- [ ] Không defect critical/blocker mở.

---
**Liên kết:** Story [`STORY-001`](../stories/STORY-001-booking-pass-refund-reason.md) · Contract [`payments-refund` v2](../../../../contracts/payments-refund.contract.md)
