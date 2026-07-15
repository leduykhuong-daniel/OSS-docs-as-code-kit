# Non-Functional Requirements (NFR — Yêu cầu Phi Chức năng)

## Vai trò

NFR (Non-Functional Requirements — yêu cầu phi chức năng) mô tả các **thuộc tính chất lượng** mà hệ thống phải đạt — hiệu năng, bảo mật, khả năng mở rộng và các "-ilities" tương tự. Mỗi NFR ghép một metric (chỉ số) đo được với một mục tiêu và lý do, để có thể kiểm chứng chứ không chỉ khẳng định suông.

> EN: Non-functional requirements describe quality attributes the system must meet.

## Chứa gì

- [`NFR-001-refund-latency.md`](NFR-001-refund-latency.md) — Yêu cầu phi chức năng về độ trễ (latency) của Refund API: thời gian phản hồi p99 cho endpoint hoàn tiền của mini-app Payments, đảm bảo trải nghiệm người dùng khi Booking và Wallet gọi API này.

## Truy vết (Upstream/Downstream)

- **Upstream:** **PRD** trong [`../../01-product/prd/`](../../01-product/prd/README.md); được định hướng bởi **ADR** trong [`../../03-design/adr/`](../../03-design/adr/README.md).
- **Downstream:** Ràng buộc **Epic/Story** trong [`../../04-delivery/`](../../04-delivery/README.md) và được kiểm định bởi **Test Plan** trong [`../../04-delivery/test-plans/`](../../04-delivery/test-plans/README.md).

## Template tham chiếu

[`../../../../../../../templates/product-docs/02-requirements/non-functional/README.md`](../../../../../../templates/product-docs/02-requirements/non-functional/README.md)

## Người sở hữu

**Tech Lead / Architect (Kiến trúc sư)**.
