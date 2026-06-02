# commands/ — Slash command

> **Vai trò:** chứa các slash command của Claude Code cho quy trình docs-as-code (ví dụ khởi tạo docs cho một dự án).

## Chứa gì

- Mỗi command = một file `.md` với frontmatter `description`.
- Ví dụ: [`docs-init.md`](docs-init.md) — bootstrap docs-as-code cho một repo.

## Quy ước

- Tên file: kebab-case, trùng tên lệnh.
- Command là lớp mỏng — logic chính nằm ở `skills/`.
