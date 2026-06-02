---
id: CONTRACT-shell-to-miniapp
title: "Shell ↔ Mini-app host contract"
version: 1.0.0
status: active
provider: shell
consumers: [payments, booking, wallet, rewards]
owner: "@team-shell"
created: "2025-10-01"
updated: "2026-06-02"
language: vi
---

# Contract — Shell ↔ Mini-app

> Hợp đồng *mọi* mini-app phải tuân theo để được shell host. Khác với [`payments-refund`](payments-refund.contract.md) (chỉ liên quan vài đội), contract này áp dụng cho **toàn bộ** mini-app.

## 1. Vòng đời (lifecycle)

Shell gọi các hook sau theo đúng thứ tự:

| Hook | Khi nào | Mini-app phải |
|------|---------|---------------|
| `onMount(ctx)` | Shell nạp mini-app | Khởi tạo, nhận `ctx` (token, locale, theme) |
| `onResume()` | Người dùng quay lại | Làm mới dữ liệu nếu cần |
| `onPause()` | Người dùng rời đi | Lưu trạng thái, dừng polling |
| `onUnmount()` | Shell giải phóng | Dọn tài nguyên |

## 2. Navigation (điều hướng)

- Mini-app khai báo `rootRoute` trong manifest (ví dụ `/booking`).
- Chuyển *liên* mini-app **phải** qua `ctx.navigate(targetMiniApp, params)` — không hard-code URL của mini-app khác.
- Back-stack do shell quản lý; mini-app không tự ý đóng shell.

## 3. Auth handshake

```mermaid
sequenceDiagram
    participant U as Người dùng
    participant S as Shell
    participant M as Mini-app
    U->>S: Đăng nhập một lần
    S->>S: Giữ phiên gốc
    U->>S: Mở mini-app
    S->>M: onMount(ctx = { token, locale, theme })
    M->>M: Gắn token vào request liên-mini-app
```

- Token là **scoped token** *(phạm vi hẹp)*, hết hạn ngắn; mini-app xin shell cấp lại khi `401`.
- Mini-app **không** lưu credential gốc của người dùng.

## 4. Liên hệ golden thread

Khi Booking gọi `/refunds` của Payments, token đính kèm đến từ `ctx.token` của handshake này. Còn *hình dạng* request (gồm field `reason` bắt buộc) do contract [`payments-refund`](payments-refund.contract.md) quy định, **không** phải contract này. Tách bạch: shell lo *ai được gọi*, payments-refund lo *gọi thế nào*.

## 5. Vòng đời contract

Đây là contract nền tảng, đổi rất hiếm. Mọi thay đổi đều coi là breaking (ảnh hưởng toàn bộ mini-app) → bump major + thông báo tất cả 4 đội.
