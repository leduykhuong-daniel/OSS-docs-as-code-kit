# 02-requirements — Yêu cầu

## Vai trò

Tầng yêu cầu của NovaApp biến PRD thành các **yêu cầu chính xác, có thể kiểm chứng**. Nó tách bạch *hệ thống phải làm gì* (functional — chức năng) với *làm tốt đến mức nào* (non-functional — phi chức năng). Đây là bản giao kèo mà khâu bàn giao và kiểm thử được đo lường dựa trên đó.

> EN: The requirements layer turns the PRD into precise, verifiable requirements.

## Chứa gì

- `functional/` — Functional Requirements (FR — yêu cầu chức năng).
- `non-functional/` — Non-Functional Requirements (NFR — yêu cầu phi chức năng).

## Truy vết (Upstream/Downstream)

- **Upstream:** **PRD** trong [`../01-product/prd/`](../01-product/prd/README.md).
- **Downstream:** **Epic/Story** trong [`../04-delivery/`](../04-delivery/README.md) và **Test Plan** kiểm chứng chúng.

Vị trí trong chuỗi: `BRD → PRD → **FR/NFR** → Epic → Story → Test`.

## Thư mục con

- [`functional/`](functional/README.md) — Yêu cầu chức năng.
- [`non-functional/`](non-functional/README.md) — Yêu cầu phi chức năng.

## Template tham chiếu

[`../../../../../templates/product-docs/02-requirements/README.md`](../../../../../templates/product-docs/02-requirements/README.md)

## Người sở hữu

**Business Analyst** (functional) và **Tech Lead / Architect** (non-functional).
