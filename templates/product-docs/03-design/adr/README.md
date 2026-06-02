# ADR — Architecture Decision Records

## Vai trò

Một ADR (Architecture Decision Record — bản ghi quyết định kiến trúc) ghi lại **một quyết định kiến trúc quan trọng duy nhất** — bối cảnh, quyết định đã ra, trạng thái và hệ quả của nó. Các ADR tạo thành một nhật ký bất biến, chỉ thêm-vào (append-only), để các đội ngũ về sau hiểu được *vì sao* hệ thống có hình hài như hiện tại.

> EN: An ADR captures a single significant architectural decision and its consequences.

## Chứa gì

- Mỗi quyết định một ADR (ví dụ "Dùng xác nhận nạp tiền dựa trên queue/hàng đợi").
- Bối cảnh, quyết định, trạng thái, hệ quả và các phương án đã cân nhắc (theo phong cách MADR).

## Quy ước đặt tên

`ADR-001-short-slug.md` — ví dụ `ADR-001-novaapp-topup-async-confirmation.md`. Các ADR được đánh số tuần tự và không bao giờ đánh số lại.

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **Architecture (kiến trúc)** ([`../architecture/`](../architecture/README.md)), **PRD** và **NFR**.
- **Downstream (phía sau):** Ràng buộc **Epic/Story** trong [`../../04-delivery/`](../../04-delivery/README.md). Một ADR đã bị thay thế (superseded) sẽ liên kết tiến về ADR thay thế nó.

## Template

[`_TEMPLATE-adr.md`](_TEMPLATE-adr.md)

## Người sở hữu

**Tech Lead / Architect (Kiến trúc sư)** (do đội ngũ kỹ thuật đề xuất và rà soát).
