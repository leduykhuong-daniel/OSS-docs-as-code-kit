<!-- Ngôn ngữ: [Tiếng Việt](README.md) | [English](README.en.md) -->

# docs-as-code-kit

> Bộ **giáo cụ** kèm **công cụ, agent, skill cài được** để áp dụng **Documentation-as-Code** (tài liệu hoá như mã nguồn) cho đội sản phẩm — ưu tiên Claude Code, hỗ trợ best-effort Cursor & Codex.

[![License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC--BY--4.0-lightgrey.svg)](LICENSE-CONTENT)
[![Claude Code Plugin](https://img.shields.io/badge/Claude%20Code-plugin-7C3AED.svg)](.claude-plugin/plugin.json)

<p align="center">
  <img src="assets/cheatsheet.webp" alt="Documentation-as-Code cheatsheet — nguyên tắc, golden thread BRD→…→Test, 13 lệnh, 4 health metric, 5 agent" width="720">
  <br>
  <sub><em>Cheatsheet toàn topic · bản chữ (tra cứu / accessibility): <a href="docs/CHEATSHEET.md">docs/CHEATSHEET.md</a></em></sub>
</p>

**Tiếng Việt** | [English](README.en.md)

---

## Đây là gì?

`docs-as-code-kit` là một **bản triển khai mẫu dạy bằng ví dụ** và là **ví dụ sống** của chính phương pháp này. Bản thân repo này là một minh hoạ chạy được của Documentation-as-Code: cấu trúc thư mục, lịch sử commit, luồng pull request (PR) và CI đều là nội dung bài học.

Phục vụ hai mục đích cùng lúc:

1. **Giáo cụ** — đào tạo một đội 20–40 người về thực hành docs-as-code.
2. **Công cụ cài được** — skill, agent, command cài vào Claude Code (và chuyển đổi cho Cursor/Codex) để thực sự *làm* docs-as-code.

> **Ngôn ngữ:** Tiếng Việt là ngôn ngữ chính. Thuật ngữ kỹ thuật giữ tiếng Anh, giải thích trong ngoặc lần đầu. Bản English: [README.en.md](README.en.md).

---

## 🚀 Bắt đầu từ đâu? (lộ trình học)

Chọn theo nhu cầu của bạn:

| Bạn là... | Đi đường này |
|---|---|
| **Mới với docs-as-code** | Đọc [7 bài học nền tảng](docs/lessons/) theo thứ tự (1 · 2 · 3A · 3B · 4 · 5 · 6) |
| **Muốn áp dụng ngay vào dự án** | Copy [`templates/product-docs/`](templates/product-docs/) vào `docs/` của repo bạn |
| **Muốn xem ví dụ thật, đầy đủ** | Đọc [`examples/nova-superapp/`](examples/nova-superapp/) — một super-app docs-as-code hoàn chỉnh để nghiên cứu |
| **Muốn cài công cụ vào Claude Code** | Xem [Cài đặt nhanh](#cài-đặt-nhanh-claude-code) bên dưới |
| **Muốn hiểu toàn repo** | Mỗi thư mục có `README.md` mô tả vai trò — cứ mở thư mục là hiểu |

### Lộ trình 7 bài học nền tảng (Track A)

| # | Bài học | Nội dung |
|---|---|---|
| 1 | [Tại sao Docs-as-Code](docs/lessons/fundamentals/lesson-1-tai-sao-docs-as-code.md) | Nguyên lý + 4 thói quen + bối cảnh super-app/mini-app |
| 2 | [Viết bằng Markdown](docs/lessons/fundamentals/lesson-2-viet-bang-markdown.md) | Authoring, frontmatter, diagram-as-code |
| 3A | [Kiến trúc tài liệu & Traceability](docs/lessons/fundamentals/lesson-3-kien-truc-tai-lieu-traceability.md) | BRD → PRD → FR → User Story → Test |
| 3B | [Contract: Hợp đồng API giữa các đội](docs/lessons/fundamentals/lesson-3b-contract-folder-repo.md) | Contract anatomy, folder/repo, versioning, vòng đời |
| 4 | [Git & Pull Request cho docs](docs/lessons/fundamentals/lesson-4-git-pull-request.md) | Cộng tác, review docs như code |
| 5 | [Tự động hoá & Mở rộng](docs/lessons/fundamentals/lesson-5-tu-dong-hoa-mo-rong.md) | CI/CD, docs site, rollout đội |
| 6 | [Capstone — Chiến lược cho Super-App](docs/lessons/fundamentals/lesson-6-capstone-super-app.md) | Tổng kết + case study end-to-end (repo, contracts, Git, CI/CD) |

### 🖼️ Tóm tắt bằng hình (infographic)

<p align="center">
  <a href="docs/lessons/fundamentals/lesson-1-tai-sao-docs-as-code.md"><img src="assets/lesson-1.webp" width="150" alt="Tóm tắt Lesson 1 — Tại sao Docs-as-Code"></a>
  <a href="docs/lessons/fundamentals/lesson-2-viet-bang-markdown.md"><img src="assets/lesson-2.webp" width="150" alt="Tóm tắt Lesson 2 — Viết bằng Markdown"></a>
  <a href="docs/lessons/fundamentals/lesson-3-kien-truc-tai-lieu-traceability.md"><img src="assets/lesson-3a.webp" width="150" alt="Tóm tắt Lesson 3A — Kiến trúc tài liệu & Traceability"></a>
  <a href="docs/lessons/fundamentals/lesson-3b-contract-folder-repo.md"><img src="assets/lesson-3b.webp" width="150" alt="Tóm tắt Lesson 3B — Contract giữa các đội"></a>
  <a href="docs/lessons/fundamentals/lesson-4-git-pull-request.md"><img src="assets/lesson-4.webp" width="150" alt="Tóm tắt Lesson 4 — Git & Pull Request"></a>
  <a href="docs/lessons/fundamentals/lesson-5-tu-dong-hoa-mo-rong.md"><img src="assets/lesson-5.webp" width="150" alt="Tóm tắt Lesson 5 — Tự động hoá & Mở rộng"></a>
  <a href="docs/lessons/fundamentals/lesson-6-capstone-super-app.md"><img src="assets/lesson-6.webp" width="150" alt="Tóm tắt Lesson 6 — Capstone Super-App"></a>
  <br>
  <sub><em>Bấm vào ảnh để mở bài học tương ứng.</em></sub>
</p>

> **Track B — Agentic Workflow** (dùng AI agent với docs-as-code): giáo trình *sắp ra mắt*. Công cụ nền đã có — xem mục **Lệnh lifecycle docs-as-code** bên dưới.

---

## Cài đặt nhanh (Claude Code)

```bash
# Thêm marketplace rồi cài plugin
/plugin marketplace add leduykhuong-daniel/OSS-docs-as-code-kit
/plugin install docs-as-code
```

Hoặc clone về xem cấu trúc trực tiếp:

```bash
git clone https://github.com/leduykhuong-daniel/OSS-docs-as-code-kit.git
```

## Lệnh lifecycle docs-as-code

Skill `docs-as-code-lifecycle` đóng gói **13 lệnh `docs-as-code:*`** tự động hoá từng giai đoạn vòng đời tài liệu. Trong Claude Code, gõ:

| Lệnh | Làm gì | Giai đoạn |
|---|---|---|
| `docs-as-code:learn` | Claude giới thiệu + hướng dẫn bạn về docs-as-code | Learn |
| `docs-as-code:onboard` | Đánh giá độ trưởng thành của team → lộ trình adopt riêng | Onboard |
| `docs-as-code:init` | Đánh giá repo + dựng khung `product-docs/` + CI | Khởi tạo |
| `docs-as-code:migrate <source>` | Đưa tài liệu cũ (Word/PDF/Confluence) vào cấu trúc product-docs | Migrate |
| `docs-as-code:new <type> <slug>` | Tạo artifact (brd/prd/fr/nfr/adr/epic/story/test) từ template | Author |
| `docs-as-code:trace` | Dựng/kiểm ma trận traceability, báo gap | Trace |
| `docs-as-code:contract new\|bump` | Tạo / version contract giữa các đội | Contract |
| `docs-as-code:validate` | Frontmatter + lint + link-check (CI-ready) | Quality |
| `docs-as-code:audit` | Gap + drift + 4 metric sức khoẻ (health rollup) | Audit |
| `docs-as-code:review` | Checklist docs+code+contract cùng PR + gán reviewer | Workflow |
| `docs-as-code:promote <artifact>` | Chuyển status draft → active + cập nhật ngày | Lifecycle |
| `docs-as-code:diagram` | Vẽ sơ đồ traceability (Mermaid) từ frontmatter | Visualize |
| `docs-as-code:publish` | Build docs site tĩnh (VitePress/MkDocs) từ `docs/` | Publish |

> Lệnh là **lớp điều phối mỏng** — logic chạy được tại máy nằm trong [`scripts/`](scripts/) (đúng nguyên tắc Lesson 5: mọi check chạy được bằng một lệnh `bash`). Sau này extend Codex/Cursor qua [`AGENTS.md`](AGENTS.md) dùng *cùng* script, không viết lại.

## Bên trong có gì

| Đường dẫn | Là gì |
|---|---|
| [`docs/lessons/`](docs/lessons/) | **Giáo trình** — 7 bài học nền tảng (Track A) |
| [`templates/product-docs/`](templates/product-docs/) | **Kiến trúc tài liệu sản phẩm** (BRD → PRD → FR/NFR → Epic → Story → Test + traceability) — mỗi thư mục tự mô tả vai trò |
| [`skills/`](skills/) | **5 skill** — `docs-as-code-intro` (khái niệm), `docs-as-code-lifecycle` (router 13 lệnh), `docs-as-code-ci-setup`, `docs-as-code-at-scale`, `docs-as-code-metrics` |
| [`commands/`](commands/) | **13 lệnh `docs-as-code:*`** — learn, onboard, init, migrate, new, trace, contract, validate, audit, review, promote, diagram, publish |
| [`agents/`](agents/) | **5 agent** — `docs-reviewer`, `traceability-auditor`, `contract-breaking-detector`, `migration-planner`, `onboarding-coach` |
| [`AGENTS.md`](AGENTS.md) | Tầng nền cross-tool (Codex/Cursor đọc file này — chuẩn [agents.md](https://agents.md)) |
| [`docs/`](docs/) | Tài liệu bổ sung |
| [`examples/nova-superapp/`](examples/nova-superapp/) | **Ví dụ đầy đủ** — super-app NovaApp tài liệu hoá trọn vẹn (golden thread truy vết được) |
| [`scripts/`](scripts/) | Script kiểm tra (CI) |

## Hỗ trợ đa công cụ

- **Claude Code** — chính. Skill viết dạng `SKILL.md`, cấu trúc plugin đầy đủ.
- **Codex / Cursor / khác** — best-effort qua [`AGENTS.md`](AGENTS.md) (chuẩn chung) + `.cursor/rules/`.

## Documentation-as-Code, một câu

> Coi tài liệu như mã nguồn: plain text (Markdown), versioned trong Git, review qua pull request, build/kiểm tra bằng CI.

## Đóng góp

Dự án dùng mô hình **BDFL-hybrid**: nhóm core tin cậy có quyền ghi; người khác đóng góp qua pull request kèm CI + review. Xem [CONTRIBUTING.md](CONTRIBUTING.md) và [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Giấy phép

Dual-license để cân bằng adoption và ghi danh:

- **Code** (script, config, tooling) — [MIT](LICENSE)
- **Nội dung** (skill, prompt, docs, ví dụ) — [CC BY 4.0](LICENSE-CONTENT) (bắt buộc ghi danh)

## Tác giả

**Lê Duy Khương (Daniel)** — [leduykhuong.com](https://leduykhuong.com) · [GitHub](https://github.com/leduykhuong-daniel)
