# scripts/ — Script kiểm tra (CI)

> **Vai trò:** chứa script kiểm tra chất lượng, dùng cả ở máy (local) lẫn trong CI (GitHub Actions).

## Chứa gì

- [`validate-skills.sh`](validate-skills.sh) — kiểm tra `plugin.json` hợp lệ + mỗi `SKILL.md` có frontmatter `name`/`description`. Thoát mã khác 0 nếu có lỗi.

## Cách chạy

```bash
bash scripts/validate-skills.sh
```

## Liên quan

- Được gọi tự động bởi [`.github/workflows/validate.yml`](../.github/workflows/validate.yml) mỗi pull request.
- Bài học chi tiết: [Lesson 5 — Tự động hoá](../docs/lessons/fundamentals/lesson-5-tu-dong-hoa-mo-rong.md).
