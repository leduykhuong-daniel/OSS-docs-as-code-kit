# skills/ — Nguồn chân lý (SSOT)

> **Vai trò:** chứa các skill của Claude Code dưới dạng `SKILL.md`. Đây là **nguồn chân lý (source of truth)** của kit — mỗi skill là một bài học/công cụ docs-as-code độc lập, cài được.

## Chứa gì

- Mỗi skill = một thư mục con `skills/<tên-kebab>/SKILL.md`.
- `SKILL.md` có frontmatter bắt buộc: `name` và `description` (mô tả *khi nào* dùng).

## Quy ước

- Tên thư mục: kebab-case (ví dụ `docs-as-code-intro`).
- Mỗi skill kèm ít nhất một ví dụ thực hành.

## Liên quan

- Tầng cross-tool: [`AGENTS.md`](../AGENTS.md) (Codex/Cursor đọc).
- Đóng góp skill mới: xem [`CONTRIBUTING.md`](../CONTRIBUTING.md).
- Kiểm tra trước khi commit: [`scripts/validate-skills.sh`](../scripts/).
