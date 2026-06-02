<!-- Language: English first, Tiếng Việt below -->

# Contributing — docs-as-code-kit

Thank you for contributing. This project is both a teaching artifact and installable tooling,
so contributions are held to a "review docs like code" standard.

## Governance model — BDFL-hybrid

- A **trusted core team** (see [MAINTAINERS.md](MAINTAINERS.md)) has write access and can
  review + merge pull requests.
- **Everyone else** contributes via a pull request from a fork. PRs pass CI, then a maintainer
  reviews and merges.
- `main` is protected: all changes go through a pull request with at least one approving review
  and green CI — including maintainers.

## How to contribute a skill

1. Create `skills/<kebab-name>/SKILL.md`.
2. Frontmatter is required: `name` and `description` (the `description` should say *when* to use it).
3. Include at least one worked example (inline or under `examples/`).
4. Run `scripts/validate-skills.sh` locally — it must pass.
5. Open a pull request; fill in the PR template checklist.

## PR checklist (also in the PR template)

- [ ] Frontmatter present and valid (`name`, `description`)
- [ ] At least one worked example
- [ ] Docs and code changed together (no doc drift)
- [ ] `scripts/validate-skills.sh` passes
- [ ] Prose is clear and, where audience-facing, bilingual (EN + VI)

## License of contributions

By contributing you agree your code contributions are licensed under MIT and your content
contributions (docs, prompts, skills, examples) under CC BY 4.0, consistent with this repo.

---

# Đóng góp — docs-as-code-kit (Tiếng Việt)

Cảm ơn anh/bạn đã đóng góp. Dự án vừa là giáo cụ vừa là công cụ cài được, nên đóng góp được
giữ ở chuẩn "review tài liệu như review code".

## Mô hình quản trị — BDFL-hybrid

- **Nhóm core tin cậy** (xem [MAINTAINERS.md](MAINTAINERS.md)) có quyền ghi, review + merge PR.
- **Người khác** đóng góp qua pull request từ fork. PR qua CI, rồi maintainer review + merge.
- `main` được bảo vệ: mọi thay đổi qua PR + ít nhất 1 review + CI xanh — kể cả maintainer.

## Cách đóng góp một skill

1. Tạo `skills/<kebab-name>/SKILL.md`.
2. Frontmatter bắt buộc: `name` và `description` (description nên nói *khi nào* dùng).
3. Kèm ít nhất một ví dụ thực hành (inline hoặc trong `examples/`).
4. Chạy `scripts/validate-skills.sh` ở máy — phải pass.
5. Mở pull request; điền checklist trong PR template.

## Giấy phép đóng góp

Khi đóng góp, anh/bạn đồng ý phần code theo MIT và phần nội dung (docs, prompt, skill, ví dụ)
theo CC BY 4.0, nhất quán với repo này.
