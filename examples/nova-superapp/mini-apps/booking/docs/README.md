---
title: "Booking mini-app — tài liệu"
status: published
owner: "@team-booking"
language: vi
---

# Booking mini-app

> Mini-app **Booking** *(đặt chỗ)* cho phép người dùng đặt và hủy chỗ. Khi người dùng hủy trong thời hạn miễn phí, Booking **gọi API hoàn tiền của BFF** (đội super-app) — đây là **consumer** trong golden thread của repo.

## Vai trò

| Năng lực | Mô tả |
|----------|-------|
| Đặt chỗ | Tạo đơn đặt chỗ |
| Hủy chỗ | Hủy đơn; nếu đủ điều kiện, kích hoạt hoàn tiền |
| Tích hợp refund | Gọi `POST /refunds` của BFF (đội super-app) theo contract |

## Consumer của contract refund

Booking **không** đọc code của BFF. Booking đọc contract [`bff-refund`](../../../contracts/bff-refund.contract.md) và gọi đúng theo đó. Đây chính là đường mà "Minh" của Lesson 1 đã đi *sai* vì đọc tài liệu cũ — và là chỗ docs-as-code cứu được.

## Tài liệu

- [`refund-integration.md`](refund-integration.md) — cách Booking gọi refund của BFF (dùng đúng `reason`).

## Liên kết golden thread

Booking là consumer; câu chuyện migration của Booking nằm ở [`STORY-001`](../../../docs/product-docs/04-delivery/stories/STORY-001-booking-pass-refund-reason.md).
