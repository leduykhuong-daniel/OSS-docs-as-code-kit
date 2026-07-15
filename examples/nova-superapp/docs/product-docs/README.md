# product-docs — Tài liệu Sản phẩm NovaApp

## Vai trò

Thư mục này chứa toàn bộ tài liệu sản phẩm của ví dụ NovaApp, được tổ chức theo **kiến trúc docs-as-code** (viết tài liệu như viết mã) năm tầng: từ khám phá nhu cầu cho tới bàn giao và kiểm chứng. Mỗi thư mục con tự ghi chú vai trò, người sở hữu và vị trí của nó trong chuỗi truy vết.

> EN: All NovaApp product documentation, organised as five layers of a traceable docs-as-code architecture.

## Cấu trúc

```
product-docs/
├── 00-discovery/        # Vì sao xây? BRD + nghiên cứu nhu cầu.
├── 01-product/          # Xây cái gì? PRD đặc tả sản phẩm.
├── 02-requirements/     # Chính xác phải làm gì? FR + NFR.
├── 03-design/           # Xây thế nào? ADR quyết định kiến trúc.
├── 04-delivery/         # Được xây và kiểm chứng thế nào? Epic → Story → Test.
└── traceability/        # Bản đồ đầu-cuối liên kết mọi tầng.
```

## Chuỗi truy vết của ví dụ NovaApp

`BRD-001 → PRD-001 → FR-001 + NFR-001 → ADR-001 → EPIC-001 → STORY-001 → TEST-001`

Tính năng minh hoạ: Refund API của mini-app Payments bắt buộc trường `reason`, được tiêu thụ bởi Booking (consumer), ảnh hưởng tới Wallet và Rewards.

## Template tham chiếu

[`../../../../../templates/product-docs/README.md`](../../../../templates/product-docs/README.md)
