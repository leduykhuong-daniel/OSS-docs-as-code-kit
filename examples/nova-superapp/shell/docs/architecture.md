---
title: "Kiến trúc Shell + BFF ↔ Mini-app"
status: published
owner: "@team-shell"
language: vi
---

# Kiến trúc Shell + BFF ↔ Mini-app

> Tài liệu này mô tả cách **shell** host các **mini-app**, cách **BFF** cung cấp API dùng chung, và cách các thành phần giao tiếp qua **contract**. Đây là nền tảng kiến trúc cho cả 4 mini-app của NovaApp.

## 1. Mô hình tổng thể

NovaApp theo kiến trúc **micro-frontend host/guest với BFF**: một shell (host) nạp nhiều mini-app (guest) độc lập, và một BFF (Backend-for-Frontend) cung cấp các API nghiệp vụ dùng chung. Mỗi mini-app:

- Build và deploy độc lập (đội sở hữu riêng).
- Chạy trong sandbox do shell cấp.
- Giao tiếp với BFF hoặc mini-app khác **chỉ qua contract**, không gọi code trực tiếp.

```mermaid
flowchart TD
    subgraph SHELL["Shell (host) — @team-shell"]
        NAV["Navigation router"]
        AUTH["Auth / token broker"]
        DS["Design system + i18n"]
    end
    subgraph BFF["BFF — @team-super-app"]
        REFUND["POST /refunds<br/>(API hoàn tiền dùng chung)"]
    end
    subgraph GUESTS["Mini-apps (guests)"]
        PAY["Payments — @team-payments<br/>(thanh toán / QR)"]
        BOOK["Booking — @team-booking"]
        WAL["Wallet — @team-wallet"]
        REW["Rewards — @team-rewards"]
    end
    SHELL -- "host lifecycle + token" --> GUESTS
    SHELL -- "host lifecycle + token" --> BFF
    BOOK -- "gọi qua contract bff-refund" --> BFF
    WAL  -- "gọi qua contract bff-refund" --> BFF
    REW  -- "đọc số dư qua contract wallet" --> WAL
```

> **Vì sao refund ở BFF?** Hoàn tiền là nghiệp vụ *dùng chung* — cả Booking lẫn Wallet đều gọi `/refunds`. Đặt ở BFF giúp shell kiểm soát luồng, tránh mini-app gọi trực tiếp vào nhau, và tập trung tuân thủ (compliance) tại một điểm.

## 2. Ba loại ranh giới

| Ranh giới | Contract điều phối | Ý nghĩa |
|-----------|--------------------|---------|
| **Shell → Mini-app** | [`shell-to-miniapp`](../../contracts/shell-to-miniapp.contract.md) | Vòng đời, điều hướng, auth handshake — *mọi* mini-app tuân theo |
| **Mini-app → BFF** | ví dụ [`bff-refund`](../../contracts/bff-refund.contract.md) | API dùng chung do BFF cung cấp — mini-app gọi BFF, không gọi nhau trực tiếp |
| **Mini-app → Mini-app** | (tránh; nếu cần thì qua BFF) | Phụ thuộc ngang giữa các đội — hạn chế tối đa |

## 3. Auth handshake (chi tiết)

1. Người dùng đăng nhập *một lần* tại shell.
2. Shell giữ phiên gốc, phát **token phạm vi hẹp** *(scoped token)* cho từng mini-app khi nạp.
3. Mini-app gắn token vào mọi request tới BFF hoặc mini-app khác.
4. BFF (ví dụ khi nhận `/refunds`) xác thực token *trước*, rồi mới kiểm hình dạng request theo contract của nó.

> 💡 Tách bạch quan trọng: **shell trả lời "ai được gọi"; contract trả lời "request hợp lệ trông thế nào".** Trong golden thread, shell cho phép Booking gọi `/refunds` trên BFF; còn việc request *phải có* `reason` là do contract [`bff-refund`](../../contracts/bff-refund.contract.md) quy định.

## 4. Vì sao kiến trúc này hợp với docs-as-code

Vì mini-app chỉ giao tiếp qua contract, **tài liệu ranh giới = contract**. Đổi cách hai đội nói chuyện = đổi một file contract có version, qua PR, có review của consumer. Không có "API ngầm" nào nằm ngoài tài liệu — đó là cách kiến trúc trực tiếp triệt tiêu doc drift.
