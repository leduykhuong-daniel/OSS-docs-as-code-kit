# User Stories

## Vai trò

Một User Story là **đơn vị bàn giao**: một lát chức năng nhỏ, có giá trị, được diễn đạt từ góc nhìn người dùng, kèm acceptance criteria (tiêu chí chấp nhận) rõ ràng. Story là thứ đội ngũ lên kế hoạch, xây dựng và demo mỗi vòng lặp (iteration).

> EN: A user story is the unit of delivery — a small, valuable slice from a user's view.

## Chứa gì

- Mỗi User Story một tệp.
- Câu phát biểu "As a / I want / so that" (Là một... / Tôi muốn... / để mà...), acceptance criteria (Given/When/Then — Cho trước/Khi/Thì), và liên kết tới Epic cùng FR của nó.

## Quy ước đặt tên

`STORY-001-short-slug.md` — ví dụ `STORY-001-novaapp-select-bank-account.md`.

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **Epic** ([`../epics/`](../epics/README.md)) và **FR** ([`../../02-requirements/functional/`](../../02-requirements/functional/README.md)); được định hướng bởi **UX** ([`../../03-design/ux/`](../../03-design/ux/README.md)).
- **Downstream (phía sau):** Được kiểm chứng bởi **Test Plan** trong [`../test-plans/`](../test-plans/README.md).

## Template

[`_TEMPLATE-user-story.md`](_TEMPLATE-user-story.md)

## Người sở hữu

**Quản lý Sản phẩm / Product Manager — Delivery Lead** (soạn cùng đội ngũ).
