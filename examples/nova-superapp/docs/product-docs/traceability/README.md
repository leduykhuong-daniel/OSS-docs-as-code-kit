# Traceability — Ma trận Truy vết

## Vai trò

Thư mục này lưu giữ **bản đồ đầu-cuối (end-to-end) duy nhất** liên kết mọi tầng của kiến trúc tài liệu NovaApp. Ma trận truy vết (traceability matrix) cho phép bất kỳ ai lần theo một mạch từ nhu cầu kinh doanh (BRD) tới bài test chứng minh nó đã ra mắt — và phát hiện các phần "mồ côi" (orphan: yêu cầu không có test, Story không có yêu cầu).

> EN: This folder holds the single end-to-end map linking every layer of the documentation architecture.

## Chứa gì

- [`TRACE-matrix.md`](TRACE-matrix.md) — Ma trận ánh xạ đầy đủ của ví dụ NovaApp: `BRD-001 → PRD-001 → FR-001 + NFR-001 → ADR-001 → EPIC-001 → STORY-001 → TEST-001`, kèm contract API `bff-refund` được trỏ xuyên suốt.

## Truy vết (Upstream/Downstream)

- **Upstream:** Mọi tài liệu trải khắp `00-discovery` → `04-delivery`.
- **Downstream:** Thư mục này *tiêu thụ* các liên kết; nó không cấp nguồn cho giai đoạn tiếp theo nào. Nhận định về độ phủ (coverage) phục vụ kiểm toán (audit) và phê duyệt phát hành.

## Template tham chiếu

[`../../../../../templates/product-docs/traceability/README.md`](../../../../../templates/product-docs/traceability/README.md)

## Người sở hữu

**Business Analyst** (duy trì phối hợp cùng Quản lý Sản phẩm và QA).
