# workflows — GitHub Actions Workflows

## Vai trò

Thư mục này chứa các GitHub Actions workflow (luồng tự động hoá) minh hoạ cách **kiểm tra tài liệu tự động** trong quy trình CI của NovaApp. Đây là phần thực hành cốt lõi của docs-as-code: tài liệu được kiểm tra như mã nguồn, mỗi lần có thay đổi.

> EN: GitHub Actions workflows that validate documentation on every change — docs treated like code.

## Chứa gì

- [`validate.yml`](validate.yml) — Workflow kiểm tra tính toàn vẹn của tài liệu: xác minh các liên kết nội bộ không bị gãy (broken links), kiểm tra cấu trúc thư mục và đảm bảo mọi thư mục đều có `README.md`.

## Liên kết tài liệu sản phẩm

- Nguyên tắc: Mọi thay đổi vào `docs/` và `mini-apps/*/docs/` đều kích hoạt workflow này, đảm bảo chuỗi truy vết luôn toàn vẹn.
- Tổng quan tài liệu sản phẩm: [`../../docs/product-docs/README.md`](../../docs/product-docs/README.md)
