# Test Plans

## Vai trò

Một Test Plan định nghĩa **cách kiểm chứng các yêu cầu và Story**. Nó nêu phạm vi kiểm thử, liệt kê các test case và liên kết mỗi case ngược về FR/NFR hoặc Story đang được kiểm định — khép kín vòng truy vết từ nhu cầu kinh doanh tới hành vi đã được chứng minh.

> EN: A test plan defines how requirements and stories are verified, closing the traceability loop.

## Chứa gì

- [`TEST-001-refund-reason.md`](TEST-001-refund-reason.md) — Test plan kiểm chứng việc trường `reason` bắt buộc hoạt động đúng trong Payments Refund API: các trường hợp happy path (Booking truyền `reason` hợp lệ), lỗi (thiếu trường), và biên (chuỗi rỗng). Liên kết trực tiếp tới [`FR-001`](../../02-requirements/functional/FR-001-refund-reason.md) và [`STORY-001`](../stories/STORY-001-booking-pass-refund-reason.md).

## Truy vết (Upstream/Downstream)

- **Upstream:** **User Story** ([`../stories/`](../stories/README.md)) và **FR/NFR** ([`../../02-requirements/`](../../02-requirements/README.md)).
- **Downstream:** Bằng chứng kiểm thử được tổng hợp về [`../../traceability/`](../../traceability/README.md).

## Template tham chiếu

[`../../../../../../../templates/product-docs/04-delivery/test-plans/README.md`](../../../../../../templates/product-docs/04-delivery/test-plans/README.md)

## Người sở hữu

**QA**.
