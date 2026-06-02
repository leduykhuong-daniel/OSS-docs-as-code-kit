# booking — Mini-App Booking

## Vai trò

Mini-app Booking là **consumer** (bên tiêu thụ) của Refund API do **BFF** (đội super-app) cung cấp. Khi người dùng huỷ đặt chỗ, Booking gọi Refund API và phải truyền trường bắt buộc `reason` theo contract [`bff-refund`](../../contracts/bff-refund.contract.md).

> EN: Booking mini-app consumes the Payments Refund API when a booking is cancelled.

## Chứa gì

- [`docs/refund-integration.md`](docs/refund-integration.md) — Hướng dẫn tích hợp Refund API từ phía Booking: cách truyền `reason`, xử lý lỗi và các trường hợp kiểm thử liên quan.

## Liên kết tài liệu sản phẩm

- User Story thực thi: [`STORY-001`](../../docs/product-docs/04-delivery/stories/STORY-001-booking-pass-refund-reason.md)
- Test Plan kiểm chứng: [`TEST-001`](../../docs/product-docs/04-delivery/test-plans/TEST-001-refund-reason.md)
- Contract API phía provider (BFF): [`bff-refund`](../../contracts/bff-refund.contract.md)
