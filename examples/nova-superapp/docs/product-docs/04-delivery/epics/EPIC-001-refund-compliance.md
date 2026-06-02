---
id: EPIC-001
title: "Refund compliance — thêm field reason bắt buộc"
status: in-progress       # draft | ready | in-progress | done | cancelled
owner: "Delivery Lead (Payments)"
created: "2026-05-25"
updated: "2026-06-02"
traceability:
  upstream:
    - PRD-001-refunds
    - FR-001-refund-reason
    - NFR-001-refund-latency
  informed_by:
    - ADR-001-make-refund-reason-required
    - CONTRACT-payments-refund
  downstream:
    - STORY-001-booking-pass-refund-reason
---

# EPIC-001: Refund compliance — thêm field `reason` bắt buộc

## Summary

> Đưa toàn bộ hệ sinh thái hoàn tiền của NovaApp lên contract v2: Payments thực thi `reason` bắt buộc, mọi consumer (Booking, Wallet) migrate để gửi `reason` trước hạn quy định.

## Goal

100% giao dịch hoàn tiền có lý do hợp lệ (mục tiêu [`BRD-001`](../../00-discovery/brd/BRD-001-refund-compliance.md)), không vỡ trải nghiệm consumer, giữ p95 ≤ 800 ms.

## Scope

- **In scope:** Bump contract v1→v2; provider validate `reason`; Booking migrate; Wallet migrate; contract test trong CI.
- **Out of scope:** Enum hóa lý do; báo cáo kiểm toán.

## Child stories

| Story | Title | Status |
|-------|-------|--------|
| [`STORY-001-booking-pass-refund-reason`](../stories/STORY-001-booking-pass-refund-reason.md) | Booking gửi `reason` khi gọi refund | in-progress |
| STORY-002-wallet-pass-refund-reason *(ngoài golden thread)* | Wallet gửi `reason` | ready |

## Links

- PRD: [`PRD-001`](../../01-product/prd/PRD-001-refunds.md)
- Requirements: [`FR-001`](../../02-requirements/functional/FR-001-refund-reason.md), [`NFR-001`](../../02-requirements/non-functional/NFR-001-refund-latency.md)
- Design: [`ADR-001`](../../03-design/adr/ADR-001-make-refund-reason-required.md)
- Contract: [`payments-refund` v2](../../../../contracts/payments-refund.contract.md)

## Definition of done

- [ ] Contract v2 merged; v1 deprecated kèm hạn `2026-07-01`.
- [ ] Provider từ chối request thiếu `reason` (FR-001 đạt).
- [ ] Booking + Wallet đều gửi `reason`.
- [ ] [`TEST-001`](../test-plans/TEST-001-refund-reason.md) pass; p95 ≤ 800 ms (NFR-001).
