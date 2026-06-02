---
id: TRACE-matrix
title: "NovaApp Refund-Reason — Traceability Matrix"
status: maintained        # draft | maintained | frozen
owner: "BA trưởng / Lãnh đạo sản phẩm"
created: "2026-05-28"
updated: "2026-06-02"
---

# Traceability Matrix — NovaApp (golden thread: refund-reason)

> Mỗi hàng thread *một* yêu cầu từ nghiệp vụ tới test. Ở quy mô super-app, ta thêm hai cột so với một dự án đơn lẻ: **Mini-app / Thành phần** (đội sở hữu sợi chỉ) và **Contract** (nếu sợi chỉ chạm ranh giới giữa đội). Ô trống chỉ để khi *cố ý* không áp dụng (ghi rõ ở "Gaps").

## Hàng golden thread (đầy đủ mọi mắt xích)

| Mini-app / Thành phần | BRD | PRD | FR | NFR | ADR | Contract | Epic | Story | Test |
|----------------------|-----|-----|----|-----|-----|----------|------|-------|------|
| BFF *(provider)* | [BRD-001](../00-discovery/brd/BRD-001-refund-compliance.md) | [PRD-001](../01-product/prd/PRD-001-refunds.md) | [FR-001](../02-requirements/functional/FR-001-refund-reason.md) | [NFR-001](../02-requirements/non-functional/NFR-001-refund-latency.md) | [ADR-001](../03-design/adr/ADR-001-make-refund-reason-required.md) | [bff-refund v2](../../../contracts/bff-refund.contract.md) | [EPIC-001](../04-delivery/epics/EPIC-001-refund-compliance.md) | [STORY-001](../04-delivery/stories/STORY-001-booking-pass-refund-reason.md) ¹ | [TEST-001](../04-delivery/test-plans/TEST-001-refund-reason.md) |
| Booking *(consumer)* | BRD-001 | PRD-001 | FR-001 | — | ADR-001 | bff-refund v2 *(consumer)* | EPIC-001 | STORY-001 | TEST-001 |
| Wallet *(consumer)* | BRD-001 | PRD-001 | FR-001 | — | ADR-001 | bff-refund v2 *(consumer)* | EPIC-001 | STORY-002 *(ngoài golden thread)* | — |
| Rewards *(độc lập)* | — | — | — | — | — | — | — | — | — |

> Mọi ID đều hư cấu, tham chiếu super-app **NovaApp** (BFF, Booking, Wallet, Rewards, Payments).

## Sơ đồ sợi chỉ (có contract ở giữa)

```mermaid
flowchart LR
    BRD["BRD-001"] --> PRD["PRD-001"]
    PRD --> FR["FR-001"]
    PRD --> NFR["NFR-001"]
    FR --> ADR["ADR-001"]
    ADR --> CON["CONTRACT<br/>bff-refund v2"]
    FR --> CON
    CON --> EPIC["EPIC-001"]
    NFR --> EPIC
    EPIC --> STORY["STORY-001"]
    STORY --> TEST["TEST-001"]
    CON -. "consumer" .-> BOOK["Booking refund-integration"]
    CON -. "consumer" .-> WAL["Wallet"]
```

## Coverage notes / gaps

- **Wallet** chưa có Test cho golden thread (ô Test trống) → migration Wallet (STORY-002) chưa được kiểm chứng. Đây là một *gap* có chủ đích trong ví dụ: minh hoạ rằng ma trận làm gap hiện rõ.
- **Rewards** trống mọi cột vì độc lập với golden thread — bình thường, không phải gap.
- **Booking** cột NFR trống: NFR-001 là ràng buộc *phía provider* (latency của BFF), không áp lên consumer.
- **¹ Hàng BFF (provider) — cột Story/Test:** phần việc *phía provider* (validate `reason`, trả `400`) được khoá bởi **contract v2 + ADR-001** chứ không bằng một Story riêng. STORY-001/TEST-001 ghi ở đây là *enforcement xuyên đội* (Booking gửi `reason` + test contract). Ví dụ này cố ý giữ golden thread **một sợi** cho dễ theo; ở dự án thật, provider thường có Story riêng cho logic server-side (ví dụ STORY-000 owned by đội super-app).

## How to read this matrix

- **Hàng** = một sợi chỉ yêu cầu, đầu-cuối.
- Ô **Test** trống = yêu cầu chưa kiểm chứng (gap).
- Cùng một **Contract** xuất hiện ở provider *và* consumer = thấy ngay ai phụ thuộc cái gì. Lọc `Contract = bff-refund v2` → ra đúng danh sách đội phải migrate khi v1 bị gỡ (`2026-07-01`).
- Một **Story** không có **FR** upstream = scope creep (cần một yêu cầu).
