# .github — Cấu hình GitHub

## Vai trò

Thư mục `.github/` chứa cấu hình tự động hoá (automation) dành riêng cho nền tảng GitHub của ví dụ NovaApp. Trong ngữ cảnh repo dạy docs-as-code này, nó minh hoạ cách tích hợp kiểm tra tài liệu vào quy trình CI/CD (Continuous Integration / Continuous Delivery — tích hợp và phát hành liên tục).

> EN: GitHub-specific automation config, demonstrating docs-as-code CI integration.

## Chứa gì

- [`workflows/`](workflows/README.md) — GitHub Actions workflow kiểm tra tính toàn vẹn của tài liệu (ví dụ: validate liên kết, kiểm tra frontmatter).

## Ghi chú

Nội dung thư mục này chỉ áp dụng khi repo được lưu trữ trên GitHub. Các nền tảng khác (GitLab, Gitea, Bitbucket) có thể dùng cấu trúc tương đương trong thư mục CI riêng của từng nền tảng.
