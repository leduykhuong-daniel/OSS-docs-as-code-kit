# BRD — Business Requirements Documents

## Vai trò

Một BRD (Business Requirements Document — tài liệu yêu cầu nghiệp vụ) phát biểu **vấn đề kinh doanh, mục tiêu và phạm vi** của một sáng kiến bằng ngôn ngữ nghiệp vụ — trước khi thiết kế bất kỳ giải pháp nào. Đây là tài liệu mỏ neo mà mọi tài liệu downstream đều truy vết ngược về.

> EN: A BRD states the business problem, goals, and scope before any solution is designed.

## Chứa gì

- [`BRD-001-refund-compliance.md`](BRD-001-refund-compliance.md) — Yêu cầu nghiệp vụ về tuân thủ hoàn tiền (refund compliance): bắt buộc trường `reason` (lý do) trong Refund API của mini-app Payments, phục vụ kiểm toán và báo cáo tài chính.

## Truy vết (Upstream/Downstream)

- **Upstream:** Chiến lược kinh doanh và yêu cầu từ bên liên quan.
- **Downstream:** Cấp nguồn cho **PRD** ([`../../01-product/prd/`](../../01-product/prd/README.md)).

Vị trí trong chuỗi: đây là **điểm khởi đầu** của `BRD → PRD → FR/NFR → Epic → Story → Test`.

## Template tham chiếu

[`../../../../../../../templates/product-docs/00-discovery/brd/README.md`](../../../../../../templates/product-docs/00-discovery/brd/README.md)

## Người sở hữu

**Chuyên viên Phân tích Nghiệp vụ / Business Analyst**.
