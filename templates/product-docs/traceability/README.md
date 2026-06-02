# Traceability

## Vai trò

Thư mục này lưu giữ **bản đồ đầu-cuối (end-to-end) duy nhất** liên kết mọi tầng của kiến trúc product-docs. Ma trận truy vết (traceability matrix) cho phép bất kỳ ai lần theo một mạch từ nhu cầu kinh doanh (BRD) cho tới bài test chứng minh nó đã ra mắt — và phát hiện các phần "mồ côi" (orphan: yêu cầu không có test, Story không có yêu cầu).

> EN: This folder holds the single end-to-end map linking every layer of the architecture.

## Chứa gì

- Ma trận truy vết ánh xạ `BRD → PRD → FR → NFR → Epic → Story → Test`.
- Tùy chọn: báo cáo độ phủ (coverage)/khoảng trống (gap) dẫn xuất từ ma trận.

## Quy ước đặt tên

`TRACE-matrix.md` cho ma trận tổng, hoặc `TRACE-<scope>.md` cho một góc nhìn theo phạm vi — ví dụ `TRACE-novaapp-wallet.md`.

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** Mọi tài liệu trải khắp `00-discovery` → `04-delivery`.
- **Downstream (phía sau):** Nhận định về độ phủ cho các bên liên quan, kiểm toán (audit) và phê duyệt phát hành. Thư mục này *tiêu thụ* các liên kết; nó không cấp nguồn cho một giai đoạn tiếp theo nào.

## Template

[`_TEMPLATE-traceability-matrix.md`](_TEMPLATE-traceability-matrix.md)

## Người sở hữu

**Chuyên viên Phân tích Nghiệp vụ / Business Analyst** (duy trì phối hợp cùng Quản lý Sản phẩm / Product Manager và QA).
