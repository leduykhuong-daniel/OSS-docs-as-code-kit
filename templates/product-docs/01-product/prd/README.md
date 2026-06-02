# PRD — Product Requirements Documents

## Vai trò

Một PRD (Product Requirements Document — tài liệu yêu cầu sản phẩm) là **đặc tả sản phẩm chính thức**: nó định nghĩa tổng quan, vấn đề, mục tiêu và phi-mục-tiêu (non-goals), persona (chân dung người dùng đại diện), tóm tắt yêu cầu và chỉ số thành công của sản phẩm. Đây là nguồn để dẫn xuất các yêu cầu functional (chức năng) và non-functional (phi chức năng) một cách chính xác.

> EN: A PRD is the authoritative product specification from which precise requirements are derived.

## Chứa gì

- Mỗi sản phẩm hoặc tính năng lớn có một PRD.
- Tổng quan, vấn đề, mục tiêu/phi-mục-tiêu, persona, tóm tắt yêu cầu, chỉ số thành công và liên kết tới các FR.

## Quy ước đặt tên

`PRD-001-short-slug.md` — ví dụ `PRD-001-novaapp-wallet-topup.md`.

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **BRD** trong [`../../00-discovery/brd/`](../../00-discovery/brd/README.md) và brief trong [`../product-brief/`](../product-brief/README.md).
- **Downstream (phía sau):** Cấp nguồn cho **Functional Requirements (yêu cầu chức năng)** trong [`../../02-requirements/functional/`](../../02-requirements/functional/README.md) và **Non-Functional Requirements (yêu cầu phi chức năng)** trong [`../../02-requirements/non-functional/`](../../02-requirements/non-functional/README.md).

Vị trí trong chuỗi: `BRD → **PRD** → FR/NFR → Epic → User Story → Test`.

## Template

[`_TEMPLATE-prd.md`](_TEMPLATE-prd.md)

## Người sở hữu

**Quản lý Sản phẩm / Product Manager**.
