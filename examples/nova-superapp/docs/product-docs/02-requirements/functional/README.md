# Functional Requirements (FR — Yêu cầu Chức năng)

## Vai trò

FR (Functional Requirements — yêu cầu chức năng) mô tả **hành vi cụ thể mà hệ thống phải thể hiện** — actor (tác nhân), điều kiện tiền đề, bản thân hành vi, và acceptance criteria (tiêu chí chấp nhận). Mỗi FR là nguyên tử (atomic — không thể chia nhỏ thêm) và kiểm thử được.

> EN: Functional requirements describe specific, verifiable behaviour the system must exhibit.

## Chứa gì

- [`FR-001-refund-reason.md`](FR-001-refund-reason.md) — Yêu cầu chức năng cốt lõi của chuỗi ví dụ: Payments API phải bắt buộc trường `reason` trong mọi yêu cầu hoàn tiền. Được hiện thực bởi [`EPIC-001`](../../04-delivery/epics/EPIC-001-refund-compliance.md) và [`STORY-001`](../../04-delivery/stories/STORY-001-booking-pass-refund-reason.md).

## Truy vết (Upstream/Downstream)

- **Upstream:** **PRD** trong [`../../01-product/prd/`](../../01-product/prd/README.md).
- **Downstream:** **Epic/Story** trong [`../../04-delivery/`](../../04-delivery/README.md) và **Test Plan** trong [`../../04-delivery/test-plans/`](../../04-delivery/test-plans/README.md).

## Template tham chiếu

[`../../../../../../../templates/product-docs/02-requirements/functional/README.md`](../../../../../../templates/product-docs/02-requirements/functional/README.md)

## Người sở hữu

**Chuyên viên Phân tích Nghiệp vụ / Business Analyst**.
