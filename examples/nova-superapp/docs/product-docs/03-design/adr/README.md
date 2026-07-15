# ADR — Architecture Decision Records

## Vai trò

Một ADR (Architecture Decision Record — bản ghi quyết định kiến trúc) ghi lại **một quyết định kiến trúc quan trọng duy nhất** — bối cảnh, quyết định đã ra, trạng thái và hệ quả. Các ADR tạo thành nhật ký bất biến để đội ngũ về sau hiểu được *vì sao* hệ thống có hình hài như hiện tại.

> EN: An ADR captures a single significant architectural decision and its consequences.

## Chứa gì

- [`ADR-001-make-refund-reason-required.md`](ADR-001-make-refund-reason-required.md) — Quyết định bắt buộc trường `reason` trong Payments Refund API ở tầng contract (contract — hợp đồng API giữa mini-apps), thay vì chỉ validate ở tầng ứng dụng. Quyết định này định hướng cho [`EPIC-001`](../../04-delivery/epics/EPIC-001-refund-compliance.md) và [`STORY-001`](../../04-delivery/stories/STORY-001-booking-pass-refund-reason.md).

## Truy vết (Upstream/Downstream)

- **Upstream:** **PRD** và **NFR** ([`../../02-requirements/non-functional/`](../../02-requirements/non-functional/README.md)).
- **Downstream:** Ràng buộc (cross-cutting) **Epic/Story** trong [`../../04-delivery/`](../../04-delivery/README.md).

## Template tham chiếu

[`../../../../../../../templates/product-docs/03-design/adr/README.md`](../../../../../../templates/product-docs/03-design/adr/README.md)

## Người sở hữu

**Tech Lead / Architect (Kiến trúc sư)**.
