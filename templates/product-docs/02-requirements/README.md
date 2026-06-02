# 02 — Requirements (Yêu cầu)

## Vai trò

Tầng yêu cầu biến PRD thành các **yêu cầu chính xác, có thể kiểm chứng**. Nó tách bạch *hệ thống phải làm gì* (functional — chức năng) với *làm tốt đến mức nào* (non-functional — phi chức năng). Các yêu cầu này là bản giao kèo mà khâu bàn giao và kiểm thử được đo lường dựa trên đó.

> EN: The requirements layer turns the PRD into precise, verifiable requirements.

## Chứa gì

- Functional Requirements (FR — yêu cầu chức năng) — hành vi quan sát được của hệ thống.
- Non-Functional Requirements (NFR — yêu cầu phi chức năng) — hiệu năng, bảo mật, khả năng mở rộng, tính sẵn sàng và các thuộc tính chất lượng khác.

## Quy ước đặt tên

- Functional: `FR-001-short-slug.md` (trong `functional/`).
- Non-functional: `NFR-001-short-slug.md` (trong `non-functional/`).

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **PRD** trong [`../01-product/prd/`](../01-product/prd/README.md).
- **Downstream (phía sau):** Cấp nguồn cho **Epic** và **User Story** trong [`../04-delivery/`](../04-delivery/README.md), cùng các **Test Plan** kiểm chứng chúng. Thiết kế (`../03-design/`) ràng buộc cách thức đáp ứng yêu cầu.

Vị trí trong chuỗi: `BRD → PRD → **FR/NFR** → Epic → User Story → Test`.

## Thư mục con

- [`functional/`](functional/README.md) — Functional Requirements.
- [`non-functional/`](non-functional/README.md) — Non-Functional Requirements.

## Người sở hữu

**Chuyên viên Phân tích Nghiệp vụ / Business Analyst** (functional) và **Tech Lead / Architect (Kiến trúc sư)** (non-functional).
