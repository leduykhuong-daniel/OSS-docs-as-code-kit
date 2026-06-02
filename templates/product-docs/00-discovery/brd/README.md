# BRD — Business Requirements Documents

## Vai trò

Một BRD (Business Requirements Document — tài liệu yêu cầu nghiệp vụ) phát biểu **vấn đề kinh doanh, mục tiêu và phạm vi** của một sáng kiến bằng ngôn ngữ nghiệp vụ — trước khi thiết kế bất kỳ giải pháp sản phẩm hay kỹ thuật nào. Đây là tài liệu mỏ neo mà mọi tài liệu downstream (phía sau) đều truy vết (traceability — lần theo nguồn gốc) ngược về.

> EN: A BRD states the business problem, goals, and scope before any solution is designed.

## Chứa gì

- Mỗi sáng kiến kinh doanh hoặc năng lực lớn có một BRD.
- Vấn đề kinh doanh, mục tiêu, ranh giới in/out-of-scope (trong/ngoài phạm vi), bên liên quan, chỉ số thành công và ràng buộc.

## Quy ước đặt tên

`BRD-001-short-slug.md` — ví dụ `BRD-001-novaapp-wallet-topup.md`.

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** Chiến lược kinh doanh, yêu cầu từ bên liên quan và nghiên cứu trong [`../research/`](../research/README.md).
- **Downstream (phía sau):** Cấp nguồn cho một hoặc nhiều **PRD** trong [`../../01-product/prd/`](../../01-product/prd/README.md).

## Template

[`_TEMPLATE-brd.md`](_TEMPLATE-brd.md)

## Người sở hữu

**Chuyên viên Phân tích Nghiệp vụ / Business Analyst**.
