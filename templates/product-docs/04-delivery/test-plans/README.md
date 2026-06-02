# Test Plans

## Vai trò

Một Test Plan định nghĩa **cách kiểm chứng các yêu cầu và Story**. Nó nêu phạm vi kiểm thử, liệt kê các test case, và liên kết mỗi case ngược về FR/NFR hoặc Story mà nó kiểm định — khép kín vòng truy vết (traceability) từ nhu cầu kinh doanh tới hành vi đã được chứng minh.

> EN: A test plan defines how requirements and stories are verified, closing the loop.

## Chứa gì

- Mỗi Epic, cụm Story, hoặc đợt phát hành có một Test Plan.
- Phạm vi, một bảng test case, và liên kết tới FR/NFR/Story đang được kiểm chứng.

## Quy ước đặt tên

`TEST-001-short-slug.md` — ví dụ `TEST-001-novaapp-wallet-topup.md`.

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **User Story** ([`../stories/`](../stories/README.md)) và **FR/NFR** ([`../../02-requirements/`](../../02-requirements/README.md)).
- **Downstream (phía sau):** Bằng chứng/kết quả kiểm thử, được tổng hợp về [`../../traceability/`](../../traceability/README.md).

## Template

[`_TEMPLATE-test-plan.md`](_TEMPLATE-test-plan.md)

## Người sở hữu

**QA**.
