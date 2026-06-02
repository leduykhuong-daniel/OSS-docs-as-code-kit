# shell — Ứng dụng Vỏ (Shell App)

## Vai trò

Shell là **ứng dụng chủ** (host application) của NovaApp: nó tải và điều phối bốn mini-app (Payments, Booking, Wallet, Rewards) vào một trải nghiệm người dùng thống nhất. Shell không chứa logic nghiệp vụ — vai trò của nó là định tuyến (routing), quản lý vòng đời mini-app và cung cấp các dịch vụ dùng chung (xác thực, điều hướng, cầu nối nền tảng).

> EN: The shell is the host app that loads and orchestrates all four mini-apps.

## Chứa gì

- [`docs/architecture.md`](docs/architecture.md) — Kiến trúc tổng thể của shell: cách mini-apps được tải, giao tiếp và chia sẻ context.

## Liên kết tài liệu sản phẩm

- Kiến trúc quyết định: [`ADR-001`](../docs/product-docs/03-design/adr/ADR-001-make-refund-reason-required.md)
- Tổng quan tài liệu sản phẩm: [`docs/product-docs/`](../docs/product-docs/README.md)
