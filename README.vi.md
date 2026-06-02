<!-- Language: [English](README.md) | [Tiếng Việt](README.vi.md) -->

# docs-as-code-kit

> Một **bộ giáo cụ** kèm **công cụ, agent, skill cài được** để áp dụng **Documentation-as-Code** cho đội sản phẩm — ưu tiên Claude Code, hỗ trợ best-effort Cursor & Codex.

[![License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC--BY--4.0-lightgrey.svg)](LICENSE-CONTENT)

[English](README.md) | **Tiếng Việt**

---

## Đây là gì?

`docs-as-code-kit` là một **bản triển khai mẫu dạy bằng ví dụ**. Bản thân repo này là một minh hoạ chạy được của Documentation-as-Code: cấu trúc thư mục, lịch sử commit, luồng pull request và CI đều là nội dung bài học.

Phục vụ hai mục đích cùng lúc:

1. **Giáo cụ** — để đào tạo đội 20–40 người về docs-as-code.
2. **Công cụ cài được** — skill, agent, command cài vào Claude Code (và chuyển đổi cho Cursor/Codex) để thực sự *làm* docs-as-code.

## Bắt đầu nhanh (Claude Code)

```bash
# Thêm marketplace rồi cài plugin
/plugin marketplace add leduykhuong-daniel/OSS-docs-as-code-kit
/plugin install docs-as-code-kit
```

Hoặc clone về xem cấu trúc trực tiếp:

```bash
git clone https://github.com/leduykhuong-daniel/OSS-docs-as-code-kit.git
```

## Bên trong có gì

| Đường dẫn | Là gì |
|------|------|
| `skills/` | **Nguồn chân lý** — các file `SKILL.md` của Claude Code (bài học + công cụ docs-as-code) |
| `commands/` | Slash command |
| `agents/` | Subagent |
| `AGENTS.md` | Tầng nền cross-tool (Codex/Cursor/Copilot đọc file này — chuẩn [agents.md](https://agents.md)) |
| `.cursor/rules/` | Rule trỏ cho Cursor (best-effort) |
| `docs/` | Nguồn trang tài liệu bổ sung |
| `examples/` | Ví dụ thực hành |

## Documentation-as-Code, một câu

> Coi tài liệu như mã nguồn: plain text (Markdown), versioned trong Git, review qua pull request, build/kiểm tra bằng CI.

Xem [`docs/getting-started.md`](docs/getting-started.md) để bắt đầu.

## Đóng góp

Dự án dùng mô hình **BDFL-hybrid**: nhóm core tin cậy có quyền ghi; người khác đóng góp qua pull request kèm CI + review. Xem [CONTRIBUTING.md](CONTRIBUTING.md).

## Giấy phép

Dual-license để cân bằng adoption và ghi danh:

- **Code** (script, config, tooling) — [MIT](LICENSE)
- **Nội dung** (skill, prompt, docs, ví dụ) — [CC BY 4.0](LICENSE-CONTENT) (bắt buộc ghi danh)

## Tác giả

**Lê Duy Khương (Daniel)** — [leduykhuong.com](https://leduykhuong.com) · [GitHub](https://github.com/leduykhuong-daniel)
