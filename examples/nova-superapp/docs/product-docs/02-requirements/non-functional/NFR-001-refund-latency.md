---
id: NFR-001
title: "Refund API giữ p95 latency dù thêm validate reason"
status: approved          # draft | approved | implemented | verified | deprecated
owner: "Tech Lead (super-app, Platform)"
category: performance     # performance | security | scalability | availability | usability | maintainability | compliance
priority: must            # must | should | could | wont
created: "2026-05-20"
updated: "2026-06-02"
traceability:
  upstream:
    - PRD-001-refunds
  downstream:
    - EPIC-001-refund-compliance
    - TEST-001-refund-reason
---

# NFR-001: Refund API giữ p95 latency dù thêm validate `reason`

## Category

> Performance.

## Metric

> p95 latency của endpoint `POST /refunds` (đo từ lúc nhận request tới lúc trả response).

## Target

> **p95 ≤ 800 ms** dưới tải 300 request hoàn tiền đồng thời — *bất kể* việc thêm bước validate `reason` ở v2.

## Rationale

> Hoàn tiền nằm trên đường tới hạn (critical path) của trải nghiệm hủy đặt chỗ. Việc thêm field bắt buộc `reason` (FR-001) **không được** làm chậm API quá ngưỡng, nếu không người dùng Booking sẽ thấy hủy/hoàn tiền ì ạch.

## Measurement / verification

- **How measured:** Load test (k6) 300 concurrent `POST /refunds`, đọc p95 từ dashboard APM.
- **Verified by:** [`TEST-001-refund-reason`](../../04-delivery/test-plans/TEST-001-refund-reason.md) (case TC-03).

---
**Liên kết:** PRD [`PRD-001`](../../01-product/prd/PRD-001-refunds.md) · Epic [`EPIC-001`](../../04-delivery/epics/EPIC-001-refund-compliance.md)
