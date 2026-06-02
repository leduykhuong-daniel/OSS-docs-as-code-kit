---
title: "Wallet mini-app — tài liệu"
status: published
owner: "@team-wallet"
language: vi
---

# Wallet mini-app

> Mini-app **Wallet** *(ví)* quản lý số dư người dùng: nạp tiền, giữ số dư, chi tiêu. Wallet cũng là một **consumer** của contract hoàn tiền (khi hoàn tiền về ví).

## Vai trò

| Năng lực | Mô tả |
|----------|-------|
| Nạp tiền | Top-up số dư từ tài khoản ngân hàng liên kết |
| Số dư | Lưu và hiển thị số dư khả dụng |
| Nhận hoàn tiền | Tiêu dùng contract [`payments-refund`](../../../contracts/payments-refund.contract.md) khi tiền hoàn về ví |

## Liên quan golden thread

Wallet là **consumer thứ hai** của contract refund (sau Booking). Khi contract lên v2, Wallet cũng phải thêm field `reason` trước hạn migration `2026-07-01`. Chi tiết field: xem [contract](../../../contracts/payments-refund.contract.md) — không lặp lại ở đây.

> Tài liệu này cố ý ngắn gọn — Wallet không phải trọng tâm golden thread, chỉ minh hoạ rằng *nhiều* consumer cùng phụ thuộc một contract.
