# 03 — Design (Thiết kế)

## Vai trò

Tầng thiết kế trả lời câu hỏi **"làm thế nào"** để xây dựng sản phẩm. Nó lưu giữ kiến trúc giải pháp/hệ thống, các bản ghi quyết định (ADR — Architecture Decision Record) ghi lại những lựa chọn quan trọng, và các luồng UX. Thiết kế không nằm trên chuỗi yêu cầu tuyến tính — thay vào đó nó **định hướng** cho khâu bàn giao (Epic, Story) và ràng buộc cách thức đáp ứng yêu cầu.

> EN: The design layer answers **how** the product will be built; it informs delivery.

## Chứa gì

- Tài liệu kiến trúc (context, container, component).
- ADR (Architecture Decision Record — bản ghi quyết định kiến trúc).
- Luồng UX, wireframe và đặc tả tương tác.

## Quy ước đặt tên

- Kiến trúc: `ARCH-001-short-slug.md` (trong `architecture/`).
- ADR: `ADR-001-short-slug.md` (trong `adr/`).
- UX: `UX-001-short-slug.md` (trong `ux/`).

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **PRD** ([`../01-product/prd/`](../01-product/prd/README.md)) và **NFR** ([`../02-requirements/non-functional/`](../02-requirements/non-functional/README.md)).
- **Downstream (phía sau):** Định hướng cho **Epic/Story** trong [`../04-delivery/`](../04-delivery/README.md). (Cross-cutting — xuyên suốt, không phải một nút trên chuỗi tuyến tính.)

## Thư mục con

- [`architecture/`](architecture/README.md) — Kiến trúc hệ thống/giải pháp.
- [`adr/`](adr/README.md) — Architecture Decision Records.
- [`ux/`](ux/README.md) — Luồng UX và đặc tả tương tác.

## Người sở hữu

**Tech Lead / Architect (Kiến trúc sư)** (architecture, ADR) và **UX Designer (Nhà thiết kế trải nghiệm người dùng)** (ux).
