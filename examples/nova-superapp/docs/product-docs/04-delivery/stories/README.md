# User Stories

## Vai trò

Một User Story là **đơn vị bàn giao**: một lát chức năng nhỏ, có giá trị, được diễn đạt từ góc nhìn người dùng, kèm acceptance criteria (tiêu chí chấp nhận) rõ ràng. Story là thứ đội ngũ lên kế hoạch, xây dựng và demo mỗi vòng lặp.

> EN: A user story is the unit of delivery — a small, valuable slice from a user's view.

## Chứa gì

- [`STORY-001-booking-pass-refund-reason.md`](STORY-001-booking-pass-refund-reason.md) — Story dành cho mini-app Booking: khi gọi Refund API của Payments, Booking phải truyền trường `reason` bắt buộc. Được dẫn xuất từ [`EPIC-001`](../epics/EPIC-001-refund-compliance.md) và [`FR-001`](../../02-requirements/functional/FR-001-refund-reason.md).

## Truy vết (Upstream/Downstream)

- **Upstream:** **Epic** ([`../epics/`](../epics/README.md)) và **FR** ([`../../02-requirements/functional/`](../../02-requirements/functional/README.md)).
- **Downstream:** Được kiểm chứng bởi **Test Plan** trong [`../test-plans/`](../test-plans/README.md).

## Template tham chiếu

[`../../../../../../../templates/product-docs/04-delivery/stories/README.md`](../../../../../../templates/product-docs/04-delivery/stories/README.md)

## Người sở hữu

**Quản lý Sản phẩm / Product Manager — Delivery Lead**.
