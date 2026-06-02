# wallet — Mini-App Wallet

## Vai trò

Mini-app Wallet quản lý số dư người dùng trong hệ sinh thái NovaApp. Wallet phụ thuộc vào luồng hoàn tiền của **BFF** (đội super-app): khi một giao dịch được hoàn, số dư ví phải được cập nhật chính xác. Đây là một trong các **consumer** (bên tiêu thụ) của contract [`bff-refund`](../../contracts/bff-refund.contract.md).

> EN: Wallet mini-app manages user balance and depends on the refund flow from the BFF (super-app team).

## Chứa gì

- [`docs/`](docs/README.md) — Tài liệu kỹ thuật của Wallet, bao gồm tích hợp với luồng hoàn tiền.

## Liên kết tài liệu sản phẩm

- Yêu cầu phi chức năng áp dụng: [`NFR-001`](../../docs/product-docs/02-requirements/non-functional/NFR-001-refund-latency.md)
- Epic bao trùm: [`EPIC-001`](../../docs/product-docs/04-delivery/epics/EPIC-001-refund-compliance.md)
