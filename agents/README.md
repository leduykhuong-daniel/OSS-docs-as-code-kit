# agents/ — Subagent

> **Vai trò:** chứa định nghĩa subagent cho quy trình docs-as-code (ví dụ một agent soát tài liệu phát hiện doc drift trong pull request).

## Chứa gì

- Mỗi agent = một file định nghĩa (frontmatter `name`/`description`/`tools` + hướng dẫn).
- **5 agent** (đi sâu hơn một command đơn lẻ):
  - [`docs-reviewer`](docs-reviewer.md) — review một docs PR → BLOCK/FLAG/PASS.
  - [`traceability-auditor`](traceability-auditor.md) — audit toàn repo chuỗi traceability + scorecard.
  - [`contract-breaking-detector`](contract-breaking-detector.md) — phân loại thay đổi contract breaking/non-breaking + danh sách consumer.
  - [`migration-planner`](migration-planner.md) — khảo sát kho doc cũ → kế hoạch migrate theo tier.
  - [`onboarding-coach`](onboarding-coach.md) — đánh giá team → lộ trình adopt riêng.

## Liên quan

- Đóng góp: xem [`CONTRIBUTING.md`](../CONTRIBUTING.md).
- Track B (Agentic Workflow) của giáo trình sẽ dùng nhiều agent ở đây.
