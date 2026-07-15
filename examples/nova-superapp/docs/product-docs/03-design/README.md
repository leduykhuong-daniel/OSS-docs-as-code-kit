# 03-design — Thiết kế

## Vai trò

Tầng thiết kế của NovaApp trả lời câu hỏi **"làm thế nào"** để xây dựng sản phẩm. Nó lưu giữ các quyết định kiến trúc quan trọng (ADR). Thiết kế không nằm trên chuỗi yêu cầu tuyến tính — thay vào đó nó **định hướng** cho khâu bàn giao và ràng buộc cách thức đáp ứng yêu cầu.

> EN: The design layer answers *how* the product will be built; it informs delivery.

## Chứa gì

- Thư mục con `adr/` — Architecture Decision Records (bản ghi quyết định kiến trúc).

## Truy vết (Upstream/Downstream)

- **Upstream:** **PRD** ([`../01-product/prd/`](../01-product/prd/README.md)) và **NFR** ([`../02-requirements/non-functional/`](../02-requirements/non-functional/README.md)).
- **Downstream:** Định hướng (cross-cutting — xuyên suốt) cho **Epic/Story** trong [`../04-delivery/`](../04-delivery/README.md).

## Thư mục con

- [`adr/`](adr/README.md) — Architecture Decision Records.

## Template tham chiếu

[`../../../../../templates/product-docs/03-design/README.md`](../../../../../templates/product-docs/03-design/README.md)

## Người sở hữu

**Tech Lead / Architect (Kiến trúc sư)**.
