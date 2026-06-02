# payments — Mini-App Payments

## Vai trò

Mini-app Payments là **provider** (nhà cung cấp) của Refund API trong hệ sinh thái NovaApp. Nó cung cấp các luồng thanh toán và hoàn tiền, đồng thời sở hữu contract (hợp đồng API) `payments-refund` mà các mini-app khác (Booking, Wallet, Rewards) phải tuân thủ.

> EN: Payments mini-app owns the Refund API contract and payment flows.

## Chứa gì

- [`docs/refund-api.md`](docs/refund-api.md) — Đặc tả kỹ thuật của Refund API, bao gồm trường bắt buộc `reason` theo [`ADR-001`](../../docs/product-docs/03-design/adr/ADR-001-make-refund-reason-required.md).

## Liên kết tài liệu sản phẩm

- Yêu cầu chức năng: [`FR-001`](../../docs/product-docs/02-requirements/functional/FR-001-refund-reason.md)
- Quyết định kiến trúc: [`ADR-001`](../../docs/product-docs/03-design/adr/ADR-001-make-refund-reason-required.md)
- Epic bàn giao: [`EPIC-001`](../../docs/product-docs/04-delivery/epics/EPIC-001-refund-compliance.md)
