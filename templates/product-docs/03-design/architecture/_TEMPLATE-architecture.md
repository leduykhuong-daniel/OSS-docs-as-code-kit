---
id: ARCH-001
title: <Tên kiến trúc ngắn gọn>
status: draft            # draft | in-review | approved | deprecated
owner: <Tech Lead / Kiến trúc sư>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
language: vi
traceability:
  upstream:
    - PRD-001-<slug>
    - NFR-001-<slug>          # ràng buộc phi chức năng ảnh hưởng đến quyết định kiến trúc
  downstream:
    - ADR-001-<slug>          # quyết định kiến trúc sinh ra từ tài liệu này
---

# ARCH-001: <Tên kiến trúc ngắn gọn>

## 1. Bối cảnh (Context)

> Mô tả ngắn gọn hệ thống / tính năng này là gì, tại sao cần tài liệu này, và phạm vi (scope) được đề cập.

_Ví dụ (NovaApp):_ Tài liệu này mô tả kiến trúc luồng nạp ví (wallet top-up) — từ ứng dụng di động đến cổng thanh toán ngân hàng — đáp ứng PRD-001 và ràng buộc NFR-001 (độ trễ p95 ≤ 800 ms).

---

## 2. Góc nhìn cấp ngữ cảnh (Context View — C4 Level 1)

> Sơ đồ cho thấy hệ thống tương tác với ai / với gì từ bên ngoài.

```mermaid
graph TD
    User["Người dùng (User)"]
    System["<Tên hệ thống>"]
    ExtA["<Hệ thống ngoài A, ví dụ: Cổng ngân hàng>"]
    ExtB["<Hệ thống ngoài B, ví dụ: Dịch vụ thông báo>"]

    User -->|<hành động>| System
    System -->|<gọi API>| ExtA
    System -->|<gửi sự kiện>| ExtB
```

_Thay thế hoặc bổ sung sơ đồ trên bằng sơ đồ C4 Level 1 thực tế của dự án._

---

## 3. Góc nhìn cấp thành phần (Container View — C4 Level 2)

> Sơ đồ cho thấy các khối (container) chính bên trong hệ thống và cách chúng giao tiếp.

```mermaid
graph LR
    subgraph "<Tên hệ thống>"
        FE["<Frontend / App di động>"]
        API["<API Gateway / BFF>"]
        SVC["<Service chính>"]
        DB[("<Cơ sở dữ liệu>")]
        Queue["<Hàng đợi tin nhắn>"]
    end
    Ext["<Dịch vụ ngoài>"]

    FE -->|HTTPS| API
    API -->|gRPC / REST| SVC
    SVC -->|đọc / ghi| DB
    SVC -->|publish| Queue
    Queue -->|consume| Ext
```

_Thay thế bằng sơ đồ thực tế. Giải thích ngắn từng container bên dưới nếu cần._

| Container | Công nghệ | Vai trò |
|-----------|-----------|---------|
| <Frontend> | <React Native / Flutter / …> | <Giao diện người dùng> |
| <API Gateway> | <Kong / Nginx / …> | <Định tuyến, xác thực> |
| <Service chính> | <Node.js / Go / …> | <Nghiệp vụ lõi> |
| <Cơ sở dữ liệu> | <PostgreSQL / MongoDB / …> | <Lưu trữ dữ liệu> |

---

## 4. Luồng dữ liệu chính (Key Data Flow)

> Mô tả tuần tự hoặc sơ đồ luồng cho kịch bản (scenario) quan trọng nhất.

```mermaid
sequenceDiagram
    actor U as Người dùng
    participant FE as Frontend
    participant API as API Gateway
    participant SVC as Service chính
    participant DB as Cơ sở dữ liệu

    U->>FE: <Hành động, ví dụ: Nhấn "Nạp tiền">
    FE->>API: POST /v1/<endpoint>
    API->>SVC: <Chuyển tiếp yêu cầu>
    SVC->>DB: <Ghi / đọc>
    SVC-->>API: <Phản hồi>
    API-->>FE: <Phản hồi>
    FE-->>U: <Hiển thị kết quả>
```

---

## 5. Quyết định kiến trúc chính (Key Architecture Decisions)

> Tóm tắt các lựa chọn thiết kế quan trọng. Chi tiết được ghi trong ADR tương ứng.

| # | Quyết định | Lý do | ADR tham chiếu |
|---|-----------|-------|----------------|
| 1 | <Lựa chọn, ví dụ: Dùng hàng đợi bất đồng bộ> | <Lý do ngắn gọn> | ADR-001-<slug> |
| 2 | <Lựa chọn> | <Lý do> | ADR-002-<slug> |

---

## 6. Ràng buộc và giả định (Constraints & Assumptions)

**Ràng buộc kỹ thuật (Technical Constraints)**
- <Ràng buộc, ví dụ: Hệ thống phải triển khai trên nền tảng đám mây công cộng.>
- <Ràng buộc>

**Ràng buộc phi chức năng (NFR Constraints)**
- Tham chiếu NFR-001-<slug>: <tóm tắt ràng buộc, ví dụ: độ trễ p95 ≤ 800 ms>

**Giả định (Assumptions)**
- <Giả định, ví dụ: Cổng thanh toán bên thứ ba cung cấp SLA 99,5 %.>

---

## 7. Rủi ro và điểm cần theo dõi (Risks & Open Items)

| Rủi ro | Mức độ | Giải pháp giảm thiểu |
|--------|--------|----------------------|
| <Mô tả rủi ro> | Cao / Trung bình / Thấp | <Hành động> |

- **Câu hỏi còn mở:** <Vấn đề chưa được quyết định>

---

## 8. Tham chiếu (References)

- PRD: `PRD-001-<slug>`
- NFR: `NFR-001-<slug>`
- ADR liên quan: `ADR-001-<slug>`
