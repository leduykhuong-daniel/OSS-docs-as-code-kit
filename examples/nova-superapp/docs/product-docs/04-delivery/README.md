# 04-delivery — Bàn giao

## Vai trò

Tầng bàn giao của NovaApp là nơi các yêu cầu trở thành **công việc thực thi được và phần kiểm chứng**. Epic gom nhóm các phần việc liên quan, User Story là đơn vị bàn giao, và Test Plan chứng minh các yêu cầu đã được đáp ứng.

> EN: The delivery layer is where requirements become executable work and verification.

## Chứa gì

- `epics/` — Epic gom nhóm các Story.
- `stories/` — User Story — đơn vị bàn giao.
- `test-plans/` — Test Plan và test case kiểm định FR/NFR.

## Truy vết (Upstream/Downstream)

- **Upstream:** **FR/NFR** ([`../02-requirements/`](../02-requirements/README.md)), được định hướng bởi **Design** ([`../03-design/`](../03-design/README.md)).
- **Downstream:** Phần mềm hoạt động và bằng chứng kiểm thử; kết quả tổng hợp về [`../traceability/`](../traceability/README.md).

Vị trí trong chuỗi: `BRD → PRD → FR/NFR → **Epic → Story → Test**`.

## Thư mục con

- [`epics/`](epics/README.md) — Các khối công việc lớn.
- [`stories/`](stories/README.md) — User Story.
- [`test-plans/`](test-plans/README.md) — Test Plan và test case.

## Template tham chiếu

[`../../../../../templates/product-docs/04-delivery/README.md`](../../../../../templates/product-docs/04-delivery/README.md)

## Người sở hữu

**Quản lý Sản phẩm / Product Manager — Delivery Lead** (Epic, Story) và **QA** (Test Plan).
