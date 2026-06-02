---
title: "Lesson 5 — Tự động hoá & Mở rộng"
track: fundamentals
lesson: 5
status: draft
date: "2026-06-02"
est_pages: 5
language: vi
---

# Lesson 5 — Tự động hoá & Mở rộng

> Để **máy** canh chất lượng tài liệu giúp bạn, và giữ cho cách làm này chạy được khi đội lớn dần.
> 📖 Thuật ngữ tiếng Anh trong bài được giải thích ở [docs/GLOSSARY.md](../../GLOSSARY.md).

---

## Mục tiêu học tập

Sau bài này, bạn sẽ:

- Hiểu vì sao nên để **CI** *(máy tự chạy kiểm tra mỗi khi có thay đổi)* canh tài liệu.
- Biết 3 thứ máy kiểm tra giúp bạn: định dạng, link gãy, và frontmatter.
- Đọc hiểu một workflow GitHub Actions đơn giản chạy mỗi **pull request** (PR).
- Nắm vài nguyên tắc giữ docs-as-code chạy tốt khi đội đông lên.

---

## 1. Vì sao để máy kiểm tra giúp

Ở Lesson 4, đồng đội review tài liệu của bạn trong pull request. Nhưng có những lỗi mà bắt người đọc soi bằng mắt thì vừa mệt vừa hay sót:

- Một link trỏ tới file đã đổi tên → giờ gãy.
- Quên dòng frontmatter `title` ở đầu file.
- Bảng Markdown viết lệch cột.

Đây là việc của **máy**, không phải của người. Để máy lo mấy thứ máy móc, người review được rảnh tay tập trung vào thứ chỉ con người làm được: *tài liệu này có đúng, có rõ, có đủ không?*

> 💡 Nguyên tắc: **máy bắt lỗi vặt, người lo phán đoán.** CI là người gác cổng không bao giờ mệt.

---

## 2. Ba thứ máy kiểm tra giúp bạn

Bộ kiểm tra tài liệu cơ bản chỉ gồm 3 thứ:

| Kiểm tra | Bắt lỗi gì | Công cụ ví dụ |
|---|---|---|
| **Lint** | Định dạng Markdown sai (thiếu dòng trống, bảng lệch...) | markdownlint |
| **Link check** | Link nội bộ hoặc ngoài bị gãy | lychee, markdown-link-check |
| **Frontmatter** | Thiếu trường bắt buộc (`title`, `status`...) | script nhỏ tự viết |

Chính repo này có một script kiểm tra như vậy: [`scripts/validate-skills.sh`](../../../scripts/validate-skills.sh). Nó làm ba việc đơn giản:

1. Kiểm `plugin.json` có phải JSON hợp lệ không.
2. Kiểm `marketplace.json` có phải JSON hợp lệ không.
3. Kiểm mỗi `SKILL.md` có đủ frontmatter `name` và `description` không.

Nếu thiếu, script in dòng `ERR` và thoát với mã lỗi khác 0 — tức là "có vấn đề, dừng lại". Bạn chạy thử ngay ở máy:

```bash
bash scripts/validate-skills.sh
```

Thấy lỗi thì sửa trước khi mở PR. Đơn giản vậy thôi — một script nhỏ đã chặn được rất nhiều lỗi ngớ ngẩn.

---

## 3. Chạy tự động mỗi pull request

Chạy script ở máy thì tốt, nhưng người ta hay quên. Giải pháp: để **máy chủ tự chạy** mỗi khi có PR. Đó là việc của **GitHub Actions** *(dịch vụ chạy tự động việc của bạn mỗi khi có thay đổi trên GitHub)*.

Bạn chỉ cần một file cấu hình. Repo này dùng [`.github/workflows/validate.yml`](../../../.github/workflows/validate.yml), rút gọn còn cốt lõi:

```yaml
name: validate
on:
  pull_request:                # chạy mỗi PR
  push:
    branches: [main]           # và mỗi lần push vào main
jobs:
  validate-skills:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4              # lấy code về
      - run: bash scripts/validate-skills.sh   # chạy đúng script ở phần 2
```

Đọc nó như một câu: *"Mỗi khi có pull request (hoặc push vào main), hãy lấy code về và chạy `validate-skills.sh`."* (Snippet trên đã lược bớt bước cài Python để gọn — mở file thật để xem đầy đủ.)

Kết quả hiện ngay trong PR:

- ✅ **Xanh** — mọi kiểm tra qua, có thể merge.
- ❌ **Đỏ** — có lỗi, GitHub chặn không cho merge cho tới khi sửa.

Giờ tài liệu sai **không thể lọt vào nhánh chính**, ngay cả khi cả người viết lẫn người review đều lỡ bỏ qua. Đây chính là mảnh ghép số 4 ("CI tự kiểm tra") của Lesson 1, giờ thành hình cụ thể.

> 📌 Bắt đầu nhỏ: chỉ cần một check (ví dụ frontmatter) là đã có giá trị. Thêm lint, link-check dần sau.

---

## 4. Khi đội lớn dần

Docs-as-code chạy tốt với 3 người. Khi thành 30 người, vài nguyên tắc đơn giản giữ nó không loạn:

- **Tài liệu sống cạnh thứ nó mô tả.** Tài liệu của một phần code thì nằm trong thư mục `docs/` của phần đó — dễ tìm, dễ giữ đồng bộ.
- **Mỗi mảng có người sở hữu.** Dùng `CODEOWNERS` (Lesson 4) để mỗi thư mục tài liệu có một đội chịu trách nhiệm. Không có "tài liệu vô chủ".
- **Áp dụng từ từ, đừng ép một lần.** Bắt đầu với một đội, một loại tài liệu. Khi họ thấy lợi, các đội khác sẽ theo. Ép cả công ty đổi trong một tuần thường thất bại.
- **Theo dõi vài con số đơn giản** để biết sức khỏe tài liệu:

| Chỉ số | Câu hỏi nó trả lời |
|---|---|
| Độ phủ (coverage) | Bao nhiêu phần đã có tài liệu? |
| Độ tươi (freshness) | Tài liệu sửa lần cuối cách đây bao lâu? |
| Tỉ lệ đóng góp | Có bao nhiêu người thật sự sửa tài liệu? |

Không cần đo cầu kỳ — chỉ cần đủ để phát hiện một mảng tài liệu đang bị bỏ quên.

> 💡 **Khi nào cần một trang web tài liệu (docs site)?** Lúc đầu **không cần** — đọc Markdown thẳng trên GitHub là đủ. Chỉ khi tài liệu nhiều và có người ngoài đội cần tra cứu, bạn mới dựng một docs site (có nhiều công cụ làm việc này; chọn cái đội bạn quen). Đừng để việc dựng web làm bạn trì hoãn việc *viết* tài liệu.

---

## 🛠 Bài tập thực hành

**Phần A — Thêm một check.**
Lấy một repo bất kỳ (hoặc repo giả định của mini-app **Booking** trong NovaApp). Thêm **một** kiểm tra tự động: hoặc một markdownlint, hoặc một link-checker, chạy qua GitHub Actions mỗi PR. Mở một PR thử với một lỗi cố ý (link gãy) và xác nhận CI báo đỏ.

**Phần B — Một nguyên tắc mở rộng.**
Viết 3–4 câu: nếu đội bạn lên 30 người, bạn sẽ áp dụng nguyên tắc nào ở phần 4 trước tiên, và vì sao?

---

## Tóm tắt

- **Để máy lo lỗi vặt** (định dạng, link gãy, thiếu frontmatter) — người review rảnh tay lo phán đoán.
- Repo này có sẵn ví dụ: `scripts/validate-skills.sh` + workflow `.github/workflows/validate.yml`.
- **CI chạy mỗi PR** → tài liệu sai không lọt vào nhánh chính, dù người có lỡ bỏ qua.
- **Khi đội lớn:** tài liệu sống cạnh code · mỗi mảng có người sở hữu (`CODEOWNERS`) · áp dụng từ từ · theo dõi vài con số đơn giản.
- **Docs site chỉ dựng khi thật cần** — đừng để nó cản việc viết tài liệu.

---

## Đọc tiếp

- **Lesson 6 — Capstone:** ghép cả 5 bài thành một chiến lược hoàn chỉnh cho super-app, kèm một case study đi từ đầu đến cuối.
- **Thử ngay:** mở `.github/workflows/validate.yml` trong repo này và đọc — giờ bạn hiểu từng dòng.
