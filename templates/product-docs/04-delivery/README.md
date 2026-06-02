# 04 — Delivery (Bàn giao)

## Vai trò

Tầng bàn giao là nơi các yêu cầu trở thành **công việc thực thi được và phần kiểm chứng**. Epic gom nhóm các phần việc liên quan, User Story là đơn vị bàn giao, và Test Plan chứng minh các yêu cầu đã được đáp ứng. Đây là rìa phải của chuỗi truy vết (traceability).

> EN: The delivery layer is where requirements become executable work and verification.

## Chứa gì

- Epic gom nhóm các Story liên quan hướng tới một kết quả.
- User Story (đơn vị bàn giao) kèm acceptance criteria (tiêu chí chấp nhận).
- Test Plan và test case kiểm định FR/NFR và Story.

## Quy ước đặt tên

- Epic: `EPIC-001-short-slug.md` (trong `epics/`).
- Story: `STORY-001-short-slug.md` (trong `stories/`).
- Test plan: `TEST-001-short-slug.md` (trong `test-plans/`).

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **FR/NFR** ([`../02-requirements/`](../02-requirements/README.md)), được định hướng bởi **Design (thiết kế)** ([`../03-design/`](../03-design/README.md)).
- **Downstream (phía sau):** Phần mềm hoạt động được và **bằng chứng kiểm thử (test evidence)** của nó; kết quả tổng hợp về [`../traceability/`](../traceability/README.md).

Vị trí trong chuỗi: `BRD → PRD → FR/NFR → **Epic → User Story → Test**`.

## Thư mục con

- [`epics/`](epics/README.md) — Các khối công việc lớn.
- [`stories/`](stories/README.md) — User Story.
- [`test-plans/`](test-plans/README.md) — Test plan và test case.

## Người sở hữu

**Quản lý Sản phẩm / Product Manager — Delivery Lead** (Epic, Story) và **QA** (Test Plan).
