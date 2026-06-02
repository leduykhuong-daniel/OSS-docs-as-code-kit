# docs-as-code-kit — Tài liệu

> **Vai trò:** tài liệu bổ sung cho kit — giáo trình + hướng dẫn. Tiếng Việt là ngôn ngữ chính.

## Nội dung

- [Giáo trình (lessons/)](lessons/) — 5 bài học nền tảng (Track A) + Track B (sắp ra mắt).
- [Bắt đầu nhanh](getting-started.md) — nguyên lý + ba bước đầu tiên.
- Skill nằm trong [`../skills/`](../skills/) — mỗi `SKILL.md` là một bài học/công cụ độc lập.
- Kiến trúc tài liệu sản phẩm: [`../templates/product-docs/`](../templates/product-docs/).

## Đọc repo này như một bài học

Repo này **tự làm gương**: cách nó được tổ chức, versioned, và kiểm tra chính là thực hành nó dạy. Khi duyệt qua, để ý:

- Tài liệu nằm ở Markdown plain-text cạnh code.
- Mỗi thay đổi là một commit; thay đổi có ý nghĩa đi qua pull request.
- CI ([`.github/workflows/validate.yml`](../.github/workflows/validate.yml)) kiểm tra cấu trúc mỗi PR.
- **Mỗi thư mục có `README.md`** mô tả vai trò của nó — cứ mở thư mục là hiểu.
