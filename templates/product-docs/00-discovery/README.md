# 00 — Discovery (Khám phá)

## Vai trò

Tầng khám phá ghi nhận **lý do** một sản phẩm hoặc tính năng nên tồn tại, trước khi cam kết bất kỳ giải pháp nào. Nó lưu giữ các nhu cầu nghiệp vụ thô và phần nghiên cứu người dùng/thị trường biện minh cho khoản đầu tư. Không một tài liệu downstream (phía sau — PRD, requirements, delivery) nào được phép tồn tại nếu không truy vết (traceability — khả năng lần theo nguồn gốc) ngược về một tài liệu khám phá.

> EN: The discovery layer captures **why** a product should exist before any solution is committed.

## Chứa gì

- BRD (Business Requirements Document — tài liệu yêu cầu nghiệp vụ) mô tả vấn đề và mục tiêu kinh doanh.
- Nghiên cứu người dùng, khảo sát thị trường và phân tích đối thủ.
- Phát biểu vấn đề, định hình cơ hội và ghi chú khám phá.

## Quy ước đặt tên

- BRD: `BRD-001-short-slug.md` (trong `brd/`).
- Nghiên cứu: `RESEARCH-001-short-slug.md` (trong `research/`).

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** Chiến lược kinh doanh, yêu cầu từ bên liên quan, tín hiệu thị trường (thường nằm ngoài repo này).
- **Downstream (phía sau):** Cấp nguồn cho **PRD** (`01-product/prd/`). Nghiên cứu cấp nguồn cho BRD.

Vị trí trong chuỗi: đây là **điểm khởi đầu** của `BRD → PRD → FR/NFR → Epic → User Story → Test`.

## Thư mục con

- [`brd/`](brd/README.md) — Business Requirements Documents.
- [`research/`](research/README.md) — Nghiên cứu người dùng/thị trường hỗ trợ.

## Người sở hữu

**Chuyên viên Phân tích Nghiệp vụ / Business Analyst** (với đầu vào từ Quản lý Sản phẩm / Product Manager và các bên liên quan kinh doanh).
