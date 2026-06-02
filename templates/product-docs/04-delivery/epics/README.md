# Epics

## Vai trò

Một Epic là **một khối công việc lớn** gom nhóm các User Story liên quan hướng tới một kết quả duy nhất. Nó là cầu nối giữa các yêu cầu và những Story chi tiết mà đội ngũ thực thi, giữ cho một mục tiêu mạch lạc luôn hiển hiện xuyên suốt một sprint hoặc một đợt phát hành.

> EN: An epic is a large body of work grouping related user stories toward one outcome.

## Chứa gì

- Mỗi Epic một tệp.
- Tóm tắt, mục tiêu, phạm vi, các Story con, và liên kết tới PRD/FR mà nó hiện thực.

## Quy ước đặt tên

`EPIC-001-short-slug.md` — ví dụ `EPIC-001-novaapp-wallet-topup.md`.

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **PRD** ([`../../01-product/prd/`](../../01-product/prd/README.md)) và **FR/NFR** ([`../../02-requirements/`](../../02-requirements/README.md)); được định hướng bởi **Design (thiết kế)** ([`../../03-design/`](../../03-design/README.md)).
- **Downstream (phía sau):** Phân rã thành các **User Story** trong [`../stories/`](../stories/README.md).

## Template

[`_TEMPLATE-epic.md`](_TEMPLATE-epic.md)

## Người sở hữu

**Quản lý Sản phẩm / Product Manager — Delivery Lead**.
