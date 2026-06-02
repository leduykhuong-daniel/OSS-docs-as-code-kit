# 01 — Product (Sản phẩm)

## Vai trò

Tầng sản phẩm chuyển từ **"tại sao"** (khám phá) sang **"cái gì"** chúng ta sẽ xây dựng. Nó định hình sản phẩm bằng một brief (bản tóm tắt định hướng), đặc tả bằng một PRD và sắp xếp trình tự bằng một roadmap (lộ trình). Đây là cầu nối giữa ý định kinh doanh và các yêu cầu cụ thể.

> EN: The product layer translates **why** (discovery) into **what** we will build.

## Chứa gì

- Product brief (bản tóm tắt sản phẩm, định hình nhẹ nhàng).
- PRD (Product Requirements Document — tài liệu yêu cầu sản phẩm).
- Roadmap sắp xếp việc bàn giao theo thời gian.

## Quy ước đặt tên

- Brief: `BRIEF-001-short-slug.md` (trong `product-brief/`).
- PRD: `PRD-001-short-slug.md` (trong `prd/`).
- Roadmap: `ROADMAP-2026-Q1.md` hoặc `ROADMAP-novaapp-wallet.md` (trong `roadmap/`).

## Truy vết (Upstream/Downstream)

- **Upstream (phía trước):** **BRD** trong [`../00-discovery/brd/`](../00-discovery/brd/README.md).
- **Downstream (phía sau):** Cấp nguồn cho yêu cầu **Functional (chức năng)** và **Non-Functional (phi chức năng)** trong [`../02-requirements/`](../02-requirements/README.md).

Vị trí trong chuỗi: `BRD → **PRD** → FR/NFR → Epic → User Story → Test`.

## Thư mục con

- [`product-brief/`](product-brief/README.md) — Định hình sản phẩm trong một trang.
- [`prd/`](prd/README.md) — Đặc tả sản phẩm đầy đủ.
- [`roadmap/`](roadmap/README.md) — Góc nhìn bàn giao theo từng giai đoạn thời gian.

## Người sở hữu

**Quản lý Sản phẩm / Product Manager**.
