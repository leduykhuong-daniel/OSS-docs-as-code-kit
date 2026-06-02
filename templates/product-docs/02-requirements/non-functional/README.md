# Non-Functional Requirements (NFR)

## Vai trò

Non-Functional Requirements (NFR — yêu cầu phi chức năng) mô tả các **thuộc tính chất lượng** mà hệ thống phải đạt — hiệu năng, bảo mật, khả năng mở rộng, tính sẵn sàng và các "-ilities" tương tự. Mỗi NFR ghép một metric (chỉ số) đo được với một mục tiêu (target) và một lý do (rationale), để có thể kiểm chứng chứ không chỉ khẳng định suông.

> EN: Non-functional requirements describe quality attributes the system must meet.

## Chứa gì

- Mỗi yêu cầu phi chức năng một tệp.
- Hạng mục, metric (chỉ số), mục tiêu của nó, và lý do.

## Quy ước đặt tên

`NFR-001-short-slug.md` — ví dụ `NFR-001-novaapp-topup-latency.md`.

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **PRD** trong [`../../01-product/prd/`](../../01-product/prd/README.md); thường được định hướng bởi **Architecture / ADR** trong [`../../03-design/`](../../03-design/README.md).
- **Downstream (phía sau):** Ràng buộc **Epic/Story** trong [`../../04-delivery/`](../../04-delivery/README.md) và được kiểm định bởi **Test Plan** trong [`../../04-delivery/test-plans/`](../../04-delivery/test-plans/README.md).

## Template

[`_TEMPLATE-nfr.md`](_TEMPLATE-nfr.md)

## Người sở hữu

**Tech Lead / Architect (Kiến trúc sư)**.
