---
title: "Shell — vỏ super-app NovaApp"
status: published
owner: "@team-shell"
language: vi
---

# Shell — vỏ super-app NovaApp

> **Shell** *(lớp vỏ dùng chung)* là ứng dụng host chứa toàn bộ mini-app. Người dùng tải *một* app NovaApp; bên trong, shell điều hướng giữa Payments, Booking, Wallet, Rewards và cung cấp các dịch vụ nền tảng dùng chung.

## Vai trò của shell

| Trách nhiệm | Mô tả |
|-------------|-------|
| **Host & vòng đời** | Nạp / dừng mini-app, quản lý bộ nhớ, deep-link |
| **Điều hướng (navigation)** | Thanh tab gốc, chuyển giữa các mini-app, back-stack |
| **Auth handshake** | Đăng nhập một lần (single sign-on); phát token cho mini-app |
| **Dịch vụ chung** | Design system, i18n, telemetry, feature flag |

## Cách một mini-app "cắm vào" shell

Mini-app không tự ý gọi shell — nó tuân theo một **contract** *(hợp đồng)* rõ ràng:

1. Mini-app khai báo manifest (id, route gốc, quyền cần xin).
2. Shell nạp mini-app theo `shell-to-miniapp` contract — xem [`../../contracts/shell-to-miniapp.contract.md`](../../contracts/shell-to-miniapp.contract.md).
3. Khi người dùng mở mini-app, shell thực hiện **auth handshake**: cấp token phiên; mini-app dùng token đó gọi API của mini-app khác (ví dụ Booking gọi `/refunds` của Payments).

```mermaid
flowchart LR
    USER["Người dùng"] --> SHELL["Shell (host)"]
    SHELL -- "auth handshake + token" --> BOOK["Booking mini-app"]
    SHELL -- "auth handshake + token" --> PAY["Payments mini-app"]
    BOOK -- "gọi /refunds (kèm token)" --> PAY
```

## Liên quan tới golden thread

Khi Booking gọi API hoàn tiền của Payments (golden thread của repo này), *token* đến từ auth handshake của shell, còn *hình dạng request* (bao gồm field `reason` bắt buộc) đến từ contract [`payments-refund`](../../contracts/payments-refund.contract.md). Shell lo phần "ai được gọi"; contract lo phần "gọi thế nào".

## Tài liệu liên quan

- Kiến trúc shell ↔ mini-app: [`architecture.md`](architecture.md)
- Contract shell ↔ mini-app: [`../../contracts/shell-to-miniapp.contract.md`](../../contracts/shell-to-miniapp.contract.md)
