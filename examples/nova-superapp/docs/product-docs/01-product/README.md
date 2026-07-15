# 01-product — Đặc tả Sản phẩm

## Vai trò

Tầng sản phẩm của NovaApp chuyển từ **"tại sao"** (khám phá) sang **"cái gì"** sẽ được xây dựng. Nó đặc tả sản phẩm bằng PRD và là cầu nối giữa ý định kinh doanh và các yêu cầu kỹ thuật cụ thể.

> EN: The product layer translates *why* (discovery) into *what* will be built.

## Chứa gì

- Thư mục con `prd/` — PRD (Product Requirements Document — tài liệu yêu cầu sản phẩm).

## Truy vết (Upstream/Downstream)

- **Upstream:** **BRD** trong [`../00-discovery/brd/`](../00-discovery/brd/README.md).
- **Downstream:** Cấp nguồn cho **FR/NFR** trong [`../02-requirements/`](../02-requirements/README.md).

Vị trí trong chuỗi: `BRD → **PRD** → FR/NFR → Epic → Story → Test`.

## Thư mục con

- [`prd/`](prd/README.md) — Đặc tả sản phẩm đầy đủ.

## Template tham chiếu

[`../../../../../templates/product-docs/01-product/README.md`](../../../../../templates/product-docs/01-product/README.md)

## Người sở hữu

**Quản lý Sản phẩm / Product Manager**.
