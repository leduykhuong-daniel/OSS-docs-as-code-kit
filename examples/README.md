# examples/ — Ví dụ thực hành

> **Vai trò:** chứa các ví dụ hoàn chỉnh minh hoạ Documentation-as-Code trong thực tế, để học bằng cách *đọc một repo thật*.

## Ví dụ hiện có

### ⭐ [`nova-superapp/`](nova-superapp/) — Super-App đầy đủ

Một super-app hư cấu **NovaApp** (mini-app Payments, Booking, Wallet, Rewards) tài liệu hoá trọn vẹn theo docs-as-code. Đây là **phiên bản đã điền đầy đủ** của chiến lược trong [Lesson 6 — Capstone](../docs/lessons/fundamentals/lesson-6-capstone-super-app.md).

Có gì để nghiên cứu:

- **Cấu trúc repo** super-app: `shell/`, `bff/`, `mini-apps/`, `contracts/`, `docs/product-docs/`.
- **BFF** *(Backend-for-Frontend)* — tầng API dùng chung do đội super-app sở hữu; API hoàn tiền sống ở BFF thay vì trong mini-app Payments, vì nhiều mini-app (Booking, Wallet) cùng gọi.
- **Golden thread** *(sợi chỉ vàng)* — một tính năng ("refund cần trường bắt buộc `reason`", đúng câu chuyện Minh của Lesson 1) chảy xuyên toàn bộ chuỗi BRD → PRD → FR/NFR → ADR → Epic → Story → Test → **contract**, truy vết được qua [`TRACE-matrix.md`](nova-superapp/docs/product-docs/traceability/TRACE-matrix.md). Provider là **BFF (đội super-app)**, consumer là Booking và Wallet.
- **Contract-first** chống doc drift + CI minh hoạ + CODEOWNERS theo mini-app và BFF.

👉 Bắt đầu ở [`nova-superapp/README.md`](nova-superapp/README.md).

## Liên quan

Đóng góp thêm ví dụ: xem [`CONTRIBUTING.md`](../CONTRIBUTING.md).
