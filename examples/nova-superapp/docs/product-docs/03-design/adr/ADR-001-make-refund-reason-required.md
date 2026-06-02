---
id: ADR-001
title: "Đặt field reason của API hoàn tiền là BẮT BUỘC (breaking)"
status: accepted          # proposed | accepted | rejected | deprecated | superseded
owner: "Tech Lead (Payments)"
created: "2026-05-22"
updated: "2026-06-02"
traceability:
  upstream:
    - FR-001-refund-reason
    - NFR-001-refund-latency
  informs:
    - CONTRACT-payments-refund
    - EPIC-001-refund-compliance
  supersedes: []
  superseded_by: null
---

# ADR-001: Đặt field `reason` của API hoàn tiền là BẮT BUỘC (breaking)

## Status

> Accepted (2026-06-02).

## Context

> Quy định mới buộc lưu lý do mọi giao dịch hoàn tiền ([`FR-001`](../../02-requirements/functional/FR-001-refund-reason.md)). Câu hỏi thiết kế: làm `reason` **bắt buộc** (breaking, từ chối request thiếu) hay **optional** (non-breaking, chấp nhận thiếu)? Đồng thời phải giữ p95 latency ([`NFR-001`](../../02-requirements/non-functional/NFR-001-refund-latency.md)).

## Decision

> **Chúng tôi sẽ đặt `reason` là field bắt buộc** trong contract hoàn tiền, bump v1 → **v2** (breaking change), và **từ chối** mọi request thiếu `reason` bằng `400`.

Lý do: tuân thủ là yêu cầu *cứng* — một field optional sẽ để lọt hoàn tiền không lý do, không đạt mục tiêu 100% của [`BRD-001`](../../00-discovery/brd/BRD-001-refund-compliance.md). Vì đây là breaking change, ta kích hoạt quy trình thông báo consumer (gán review + hạn migration).

## Consequences

- **Positive:** Đảm bảo 100% hoàn tiền có lý do; tuân thủ đạt; provider thực thi cứng tại API.
- **Negative:** Breaking với Booking + Wallet — họ *phải* migrate trước `2026-07-01`, nếu không sẽ vỡ.
- **Neutral:** Cần contract v2 + tài liệu migration + contract test trong CI.

## Alternatives considered

| Alternative | Why not chosen |
|-------------|----------------|
| `reason` optional (non-breaking) | Để lọt hoàn tiền không lý do → không đạt mục tiêu tuân thủ |
| Suy ra lý do tự động phía server | Không chính xác; kiểm toán cần lý do *do consumer cung cấp* |
| Enum lý do cố định ngay v2 | Tăng phạm vi + breaking nặng hơn; hoãn sang giai đoạn sau |

---
**Quyết định này định hình:** Contract [`payments-refund` v2](../../../../contracts/payments-refund.contract.md) (đánh dấu `reason` bắt buộc + breaking).
