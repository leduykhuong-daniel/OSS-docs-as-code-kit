---
title: "Kiến trúc Shell ↔ Mini-app"
status: published
owner: "@team-shell"
language: vi
---

# Kiến trúc Shell ↔ Mini-app

> Tài liệu này mô tả cách **shell** host các **mini-app** và cách các mini-app giao tiếp với nhau qua **contract**. Đây là nền tảng kiến trúc cho cả 4 mini-app của NovaApp.

## 1. Mô hình tổng thể

NovaApp theo kiến trúc **micro-frontend host/guest**: một shell (host) nạp nhiều mini-app (guest) độc lập. Mỗi mini-app:

- Build và deploy độc lập (đội sở hữu riêng).
- Chạy trong sandbox do shell cấp.
- Giao tiếp với mini-app khác **chỉ qua contract**, không gọi code trực tiếp.

```mermaid
flowchart TD
    subgraph SHELL["Shell (host) — @team-shell"]
        NAV["Navigation router"]
        AUTH["Auth / token broker"]
        DS["Design system + i18n"]
    end
    subgraph GUESTS["Mini-apps (guests)"]
        PAY["Payments — @team-payments"]
        BOOK["Booking — @team-booking"]
        WAL["Wallet — @team-wallet"]
        REW["Rewards — @team-rewards"]
    end
    SHELL -- "host lifecycle + token" --> GUESTS
    BOOK -- "gọi qua contract payments-refund" --> PAY
    WAL  -- "gọi qua contract payments-refund" --> PAY
    REW  -- "đọc số dư qua contract wallet" --> WAL
```

## 2. Hai loại ranh giới

| Ranh giới | Contract điều phối | Ý nghĩa |
|-----------|--------------------|---------|
| **Shell → Mini-app** | [`shell-to-miniapp`](../../contracts/shell-to-miniapp.contract.md) | Vòng đời, điều hướng, auth handshake — *mọi* mini-app tuân theo |
| **Mini-app → Mini-app** | ví dụ [`payments-refund`](../../contracts/payments-refund.contract.md) | API của một provider cho consumer khác — *chỉ* các đội liên quan |

## 3. Auth handshake (chi tiết)

1. Người dùng đăng nhập *một lần* tại shell.
2. Shell giữ phiên gốc, phát **token phạm vi hẹp** *(scoped token)* cho từng mini-app khi nạp.
3. Mini-app gắn token vào mọi request liên-mini-app.
4. Provider (ví dụ Payments) xác thực token *trước*, rồi mới kiểm hình dạng request theo contract của nó.

> 💡 Tách bạch quan trọng: **shell trả lời "ai được gọi"; contract trả lời "request hợp lệ trông thế nào".** Trong golden thread, shell cho phép Booking gọi `/refunds`; còn việc request *phải có* `reason` là do contract [`payments-refund`](../../contracts/payments-refund.contract.md) quy định.

## 4. Vì sao kiến trúc này hợp với docs-as-code

Vì mini-app chỉ giao tiếp qua contract, **tài liệu ranh giới = contract**. Đổi cách hai đội nói chuyện = đổi một file contract có version, qua PR, có review của consumer. Không có "API ngầm" nào nằm ngoài tài liệu — đó là cách kiến trúc trực tiếp triệt tiêu doc drift.
