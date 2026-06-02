---
title: "BFF — Backend-for-Frontend (cổng API back-end dùng chung)"
status: published
owner: "@team-super-app"
language: vi
---

# BFF — Backend-for-Frontend

> **BFF** *(Backend-for-Frontend, cổng API back-end dùng chung)* là tầng trung gian do **đội super-app (Platform)** sở hữu. Nó tiếp nhận yêu cầu từ các mini-app và shell, rồi điều phối tới các dịch vụ phía sau — đặc biệt với các API *dùng chung bởi nhiều mini-app* (ví dụ hoàn tiền).

## Vai trò

| Năng lực | Mô tả |
|----------|-------|
| **Hoàn tiền (refund)** | Cung cấp API `POST /refunds` dùng chung cho mọi mini-app (Booking, Wallet) |
| Xác thực token | Nhận scoped token từ shell, kiểm trước khi cho qua |
| Điều phối nghiệp vụ chung | Xử lý các luồng chạm nhiều mini-app (không thuộc về một mini-app riêng lẻ) |

## Vì sao refund thuộc BFF, không thuộc Payments?

Hoàn tiền là nghiệp vụ **dùng chung**: cả Booking lẫn Wallet đều gọi `/refunds`. Nếu để Payments sở hữu, các mini-app khác phải gọi *trực tiếp* vào một mini-app — tạo ra phụ thuộc ngang giữa các đội mà shell không kiểm soát được. Đặt refund ở BFF:

- Giữ shell là trung tâm kiểm soát (ai được gọi gì).
- Cho phép thêm consumer mới (ví dụ Rewards) mà không đổi chủ sở hữu API.
- Tập trung tuân thủ (compliance) lưu lý do tại một điểm duy nhất.

## Tài liệu

- [`docs/refund-api.md`](docs/refund-api.md) — tài liệu API hoàn tiền (provider, trỏ tới contract SSOT).

## Liên kết golden thread

`BRD-001 → PRD-001 → FR-001 → ADR-001 → contract bff-refund v2 → EPIC-001 → STORY-001 → TEST-001`

> Tài liệu mẫu để học. Mọi tên đội là placeholder. Không có công ty hay cá nhân thật nào được đề cập.
