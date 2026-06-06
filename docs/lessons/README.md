# Giáo trình Documentation-as-Code

> Lộ trình học docs-as-code cho người viết tài liệu + đội sản phẩm. Tiếng Việt là ngôn ngữ chính.

Giáo trình chia 2 track (lộ trình). **Học Track A trước** — nó là nền tảng cho Track B.

## Track A — Nền tảng (Fundamentals) · 7 bài

Học theo đúng thứ tự (Lesson 3 tách thành **3A** kiến trúc + **3B** contract). Bài 1–5 dài 5–8 "trang"; **bài 6 (capstone)** dài 15–20 "trang", gói toàn bộ chiến lược cho super-app. Mỗi bài có **mục tiêu học tập**, nội dung, **bài tập thực hành**.

> 📖 Thuật ngữ tiếng Anh trong giáo trình: xem [GLOSSARY.md](../GLOSSARY.md).

| # | Bài học | Bạn sẽ học được gì |
|---|---|---|
| 1 | [Tại sao Documentation-as-Code](fundamentals/lesson-1-tai-sao-docs-as-code.md) | Vì sao tài liệu bị documentation rot, nguyên lý "coi docs như code", 4 thói quen cốt lõi |
| 2 | [Viết tài liệu bằng Markdown](fundamentals/lesson-2-viet-bang-markdown.md) | Markdown, frontmatter, diagram-as-code (Mermaid), viết cho người đọc |
| 3A | [Kiến trúc tài liệu & Traceability](fundamentals/lesson-3-kien-truc-tai-lieu-traceability.md) | Chuỗi BRD → PRD → FR/NFR → Epic → Story → Test + truy vết |
| 3B | [Contract: Hợp đồng API giữa các đội](fundamentals/lesson-3b-contract-folder-repo.md) | Contract anatomy, folder/repo, versioning, vòng đời — tài liệu *giữa* các đội |
| 4 | [Git & Pull Request cho tài liệu](fundamentals/lesson-4-git-pull-request.md) | Cộng tác qua Git, review docs như review code, CODEOWNERS |
| 5 | [Tự động hoá & Mở rộng](fundamentals/lesson-5-tu-dong-hoa-mo-rong.md) | CI/CD cho docs, docs site, rollout cho đội 20–40 người |
| 6 | [Capstone: Chiến lược cho Super-App](fundamentals/lesson-6-capstone-super-app.md) | **Tổng kết + case study**: cấu trúc repo, contracts, Git strategy, CI/CD, rollout 90 ngày |

### 🖼️ Tóm tắt bằng hình (infographic)

<p align="center">
  <a href="fundamentals/lesson-1-tai-sao-docs-as-code.md"><img src="../../assets/lesson-1.webp" width="150" alt="Tóm tắt Lesson 1 — Tại sao Docs-as-Code"></a>
  <a href="fundamentals/lesson-2-viet-bang-markdown.md"><img src="../../assets/lesson-2.webp" width="150" alt="Tóm tắt Lesson 2 — Viết bằng Markdown"></a>
  <a href="fundamentals/lesson-3-kien-truc-tai-lieu-traceability.md"><img src="../../assets/lesson-3a.webp" width="150" alt="Tóm tắt Lesson 3A — Kiến trúc tài liệu & Traceability"></a>
  <a href="fundamentals/lesson-3b-contract-folder-repo.md"><img src="../../assets/lesson-3b.webp" width="150" alt="Tóm tắt Lesson 3B — Contract giữa các đội"></a>
  <a href="fundamentals/lesson-4-git-pull-request.md"><img src="../../assets/lesson-4.webp" width="150" alt="Tóm tắt Lesson 4 — Git & Pull Request"></a>
  <a href="fundamentals/lesson-5-tu-dong-hoa-mo-rong.md"><img src="../../assets/lesson-5.webp" width="150" alt="Tóm tắt Lesson 5 — Tự động hoá & Mở rộng"></a>
  <a href="fundamentals/lesson-6-capstone-super-app.md"><img src="../../assets/lesson-6.webp" width="150" alt="Tóm tắt Lesson 6 — Capstone Super-App"></a>
  <br>
  <sub><em>Bấm vào ảnh để mở bài học tương ứng.</em></sub>
</p>

**Sau Track A:** bạn copy được [`templates/product-docs/`](../../templates/product-docs/) và vận hành một quy trình tài liệu hoàn chỉnh.

## Track B — Agentic Workflow · 5 bài (sắp ra mắt)

Dùng AI agent (Claude Code/Cursor) với docs-as-code: sinh nháp BRD/PRD/FR bằng agent, agent giữ traceability, agent review PR, xây skill cài-được, pipeline end-to-end.

> ⏳ Track B đang được triển khai — sẽ bổ sung sau.

## Cách dùng giáo trình

- **Tự học:** đọc tuần tự, làm bài tập mỗi bài trên một mini-app giả định (hoặc dự án thật của bạn).
- **Dạy nhóm:** mỗi bài ~1 buổi; bài tập làm theo nhóm nhỏ, review chéo ở Lesson 4.
- **Tham chiếu:** mỗi bài trỏ tới skill (`skills/`) và template (`templates/product-docs/`) tương ứng để thực hành ngay.

> Mọi ví dụ dùng super-app hư cấu **"NovaApp"** (mini-app Payments, Booking, Wallet, Rewards) — generic, không gắn dự án thật nào.
