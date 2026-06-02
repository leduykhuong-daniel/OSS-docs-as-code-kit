# Architecture

## Vai trò

Thư mục này lưu giữ tài liệu **kiến trúc hệ thống và giải pháp** — góc nhìn cấu trúc về cách các component (thành phần) ghép lại với nhau để đáp ứng PRD và NFR. Nó giải thích các bộ phận cấu thành, sự tương tác giữa chúng và các ràng buộc then chốt, để đội ngũ bàn giao xây dựng đúng thứ cần xây và làm đúng cách.

> EN: This folder holds system and solution architecture documents.

## Chứa gì

- Tổng quan kiến trúc và các góc nhìn theo phong cách C4 (context/container/component).
- Sơ đồ tích hợp và sơ đồ luồng dữ liệu (data-flow).
- Lựa chọn công nghệ và các ràng buộc cấu trúc then chốt.

## Quy ước đặt tên

`ARCH-001-short-slug.md` — ví dụ `ARCH-001-novaapp-wallet-topup.md`.

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **PRD** ([`../../01-product/prd/`](../../01-product/prd/README.md)) và **NFR** ([`../../02-requirements/non-functional/`](../../02-requirements/non-functional/README.md)).
- **Downstream (phía sau):** Định hướng cho **ADR** ([`../adr/`](../adr/README.md)) và **Epic/Story** trong [`../../04-delivery/`](../../04-delivery/README.md).

## Template

Không có template — tài liệu kiến trúc rất đa dạng. Hãy dùng frontmatter (siêu dữ liệu ở đầu tệp) (`id`, `title`, `status`, `owner`, `date`) và ưu tiên sơ đồ (Mermaid / C4) kèm phần diễn giải ngắn gọn.

## Người sở hữu

**Tech Lead / Architect (Kiến trúc sư)**.
