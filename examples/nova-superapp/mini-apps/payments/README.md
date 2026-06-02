# payments — Mini-App Payments

## Vai trò

Mini-app Payments xử lý các luồng thanh toán và QR trong hệ sinh thái NovaApp. Từ v2, Refund API đã được chuyển về **BFF** (đội super-app) để cung cấp dùng chung — contract hoàn tiền không còn thuộc sở hữu của mini-app này.

> EN: Payments mini-app handles payment and QR flows. The Refund API is now owned by the BFF (super-app team).

## Chứa gì

- [`docs/`](docs/README.md) — Tài liệu kỹ thuật của Payments: luồng thanh toán, QR, đối soát.

## Liên kết tài liệu sản phẩm

- Yêu cầu chức năng: [`FR-001`](../../docs/product-docs/02-requirements/functional/FR-001-refund-reason.md)
- Quyết định kiến trúc: [`ADR-001`](../../docs/product-docs/03-design/adr/ADR-001-make-refund-reason-required.md)
- Epic bàn giao: [`EPIC-001`](../../docs/product-docs/04-delivery/epics/EPIC-001-refund-compliance.md)
- Contract hoàn tiền (BFF): [`bff-refund`](../../contracts/bff-refund.contract.md)
