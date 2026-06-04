# commands/ — Slash command

> **Vai trò:** chứa các slash command của Claude Code cho quy trình docs-as-code (ví dụ khởi tạo docs cho một dự án).

## Chứa gì

- Mỗi command = một file `.md` với frontmatter `description`.
- 13 lệnh: `learn`, [`onboard`](onboard.md), `init`, [`migrate`](migrate.md), `new`, `trace`,
  `contract`, `validate`, `audit`, `review`, `promote`, [`diagram`](diagram.md), [`publish`](publish.md).
  Ví dụ: [`init.md`](init.md) — bootstrap docs-as-code cho một repo.

## Quy ước

- Tên file: kebab-case, trùng tên lệnh.
- Command là lớp mỏng — logic chạy được nằm ở `scripts/` (gọi qua `${CLAUDE_PLUGIN_ROOT}`);
  `skills/docs-as-code-lifecycle` điều phối việc chọn lệnh.
