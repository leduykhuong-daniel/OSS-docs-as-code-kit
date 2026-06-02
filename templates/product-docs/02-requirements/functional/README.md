# Functional Requirements (FR)

## Vai trò

Functional Requirements (FR — yêu cầu chức năng) mô tả **hành vi cụ thể mà hệ thống phải thể hiện** — actor (tác nhân), điều kiện tiền đề, bản thân hành vi, và acceptance criteria (tiêu chí chấp nhận) để chứng minh nó. Mỗi FR là nguyên tử (atomic — không thể chia nhỏ thêm) và kiểm thử được, dẫn xuất trực tiếp từ một yêu cầu trong PRD.

> EN: Functional requirements describe specific behavior the system must exhibit.

## Chứa gì

- Mỗi yêu cầu chức năng một tệp (hoặc một cụm nhỏ gọn các yêu cầu liên quan chặt chẽ).
- Actor (tác nhân), điều kiện tiền đề, hành vi, acceptance criteria, và liên kết upstream tới PRD.

## Quy ước đặt tên

`FR-001-short-slug.md` — ví dụ `FR-001-novaapp-wallet-topup-bank.md`.

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **PRD** trong [`../../01-product/prd/`](../../01-product/prd/README.md).
- **Downstream (phía sau):** Được hiện thực bởi **Epic/User Story** trong [`../../04-delivery/`](../../04-delivery/README.md) và được kiểm chứng bởi **Test Plan** trong [`../../04-delivery/test-plans/`](../../04-delivery/test-plans/README.md).

## Template

[`_TEMPLATE-fr.md`](_TEMPLATE-fr.md)

## Người sở hữu

**Chuyên viên Phân tích Nghiệp vụ / Business Analyst**.
