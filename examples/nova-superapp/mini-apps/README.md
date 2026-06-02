# mini-apps — Các Mini-App của NovaApp

## Vai trò

Thư mục này chứa bốn mini-app (ứng dụng con) tạo nên hệ sinh thái NovaApp. Mỗi mini-app là một đơn vị triển khai độc lập, được nhúng trong shell (vỏ ứng dụng chủ) và giao tiếp với nhau qua contract API (hợp đồng API).

> EN: Four independent mini-apps that compose the NovaApp ecosystem.

## Chứa gì

- [`payments/`](payments/README.md) — Mini-app Payments: xử lý thanh toán và QR; không còn là provider của Refund API.
- [`booking/`](booking/README.md) — Mini-app Booking: tiêu thụ (consumer) Refund API do BFF cung cấp khi đặt chỗ cần hoàn tiền.
- [`wallet/`](wallet/README.md) — Mini-app Wallet: quản lý số dư người dùng, phụ thuộc vào luồng hoàn tiền từ BFF.
- [`rewards/`](rewards/README.md) — Mini-app Rewards: điểm thưởng, có thể bị ảnh hưởng khi hoàn tiền xảy ra.

## Ghi chú kiến trúc

**BFF** (đội super-app) là **provider** (nhà cung cấp) của contract [`bff-refund`](../contracts/bff-refund.contract.md). Booking và Wallet là **consumer** (bên tiêu thụ). Payments, Rewards là mini-app độc lập không sở hữu contract hoàn tiền. Contract được ghi nhận trong [`ADR-001`](../docs/product-docs/03-design/adr/ADR-001-make-refund-reason-required.md).
