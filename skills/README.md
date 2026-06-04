# skills/ — Nguồn chân lý (SSOT)

> **Vai trò:** chứa các skill của Claude Code dưới dạng `SKILL.md`. Đây là **nguồn chân lý (source of truth)** của kit — mỗi skill là một bài học/công cụ docs-as-code độc lập, cài được.

## Chứa gì

- Mỗi skill = một thư mục con `skills/<tên-kebab>/SKILL.md`.
- `SKILL.md` có frontmatter bắt buộc: `name` và `description` (mô tả *khi nào* dùng).
- **5 skill**:
  - [`docs-as-code-intro`](docs-as-code-intro/SKILL.md) — khái niệm + 3 bước bắt đầu.
  - [`docs-as-code-lifecycle`](docs-as-code-lifecycle/SKILL.md) — router 13 lệnh vòng đời.
  - [`docs-as-code-ci-setup`](docs-as-code-ci-setup/SKILL.md) — wiring quality gate vào CI/CD.
  - [`docs-as-code-at-scale`](docs-as-code-at-scale/SKILL.md) — pattern multi-team/super-app.
  - [`docs-as-code-metrics`](docs-as-code-metrics/SKILL.md) — 4 health metric + cách diễn giải.

## Quy ước

- Tên thư mục: kebab-case (ví dụ `docs-as-code-intro`).
- Mỗi skill kèm ít nhất một ví dụ thực hành.

## Liên quan

- Tầng cross-tool: [`AGENTS.md`](../AGENTS.md) (Codex/Cursor đọc).
- Đóng góp skill mới: xem [`CONTRIBUTING.md`](../CONTRIBUTING.md).
- Kiểm tra trước khi commit: [`scripts/validate-skills.sh`](../scripts/).
