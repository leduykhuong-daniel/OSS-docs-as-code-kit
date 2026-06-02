---
title: "Lesson 5 — Tự động hoá & Mở rộng ở quy mô đội"
track: fundamentals
lesson: 5
status: draft
date: "2026-06-02"
est_pages: 8
language: vi
---

# Lesson 5 — Tự động hoá & Mở rộng ở quy mô đội

> Học cách để máy bắt lỗi tài liệu *trước* con người, dựng một docs site (trang tài liệu) khi thực sự cần, và đưa docs-as-code (tài liệu như code) lên quy mô đội 20–40 người mà không vỡ trận.
>
> 📖 Thuật ngữ tiếng Anh trong bài được giải thích ở [docs/GLOSSARY.md](../../GLOSSARY.md).

## Mục tiêu học tập

Sau bài học này, bạn sẽ:

1. Giải thích được **vì sao** tự động hoá tài liệu là khoản đầu tư đáng giá: máy bắt lỗi máy-bắt-được, con người dành sức cho phán đoán.
2. Nhận diện được ba nhóm check CI (kiểm tra tự động trong pipeline tích hợp) cho tài liệu: Markdown lint (rà lỗi định dạng), link-checker (dò liên kết hỏng), và validate frontmatter (kiểm phần metadata đầu file).
3. Đọc hiểu và mô tả chính xác CI **thật** của repo này — `scripts/validate-skills.sh` và `.github/workflows/validate.yml`.
4. Ra quyết định **khi nào** nâng từ README-first lên một docs site, và chọn generator (công cụ sinh trang) phù hợp bằng một bảng quyết định.
5. Thiết kế kiến trúc tài liệu ở quy mô lớn: README vs `docs/` vs dotfolder, khung Diátaxis, và tài liệu cho một **super-app** *(siêu ứng dụng)* nhiều **mini-app** *(ứng dụng con chạy bên trong shell)*.
6. Lập một kế hoạch rollout (triển khai) docs-as-code 30 ngày cho một đội, kèm metrics (chỉ số đo) và các failure mode (kiểu thất bại) thường gặp.

Xuyên suốt bài, chúng ta dùng một super-app **hư cấu** tên **NovaApp** — một siêu ứng dụng gồm nhiều mini-app: **Payments** (thanh toán), **Booking** (đặt chỗ), **Wallet** (ví), và **Rewards** (điểm thưởng). Mọi ví dụ về đội, repo, và quy trình đều xoay quanh NovaApp.

---

## 1. Vì sao phải tự động hoá tài liệu

Ở bốn bài trước, bạn đã viết tài liệu bằng Markdown, gắn frontmatter, dựng traceability (truy vết liên kết yêu cầu → thiết kế → kiểm thử), và đẩy thay đổi qua pull request (PR — yêu cầu hợp nhất). Tất cả việc đó **người** làm được. Vậy tại sao cần máy?

Câu trả lời ngắn: **con người mệt, máy thì không.** Reviewer (người rà soát) là tài nguyên đắt nhất và dễ kiệt sức nhất trong một đội tài liệu. Mỗi lần reviewer phải dừng lại để nhắc "link này 404 rồi" hay "thiếu trường `status` ở đầu file", họ đang đốt năng lượng vào việc mà một dòng script làm được trong 50 mili-giây — chính xác hơn, không bỏ sót vì buồn ngủ lúc 5 giờ chiều.

Hãy phân loại lỗi tài liệu thành hai nhóm:

| Nhóm lỗi | Ai nên bắt | Ví dụ |
|----------|-----------|-------|
| **Máy-bắt-được** (mechanical) | CI tự động | Link hỏng, heading nhảy cấp, frontmatter thiếu trường, JSON sai cú pháp, trailing whitespace |
| **Cần phán đoán** (judgment) | Con người | Câu này có đúng với hành vi sản phẩm không? Yêu cầu này có mâu thuẫn với yêu cầu kia? Giải thích này dễ hiểu với người mới không? |

Nguyên tắc vàng: **đẩy mọi lỗi máy-bắt-được sang máy, để con người chỉ còn phán đoán.** Khi một PR tài liệu mở ra mà CI đã xanh, reviewer biết chắc định dạng sạch, link sống, metadata đủ — họ chỉ cần đọc nội dung và hỏi câu khó. Đó là lúc review trở nên *thú vị* thay vì *bào mòn*, và đó là điều giữ chân reviewer giỏi.

Một lợi ích phụ nhưng quan trọng: **CI là người gác cổng vô tư.** Khi script báo đỏ, không ai phật lòng — máy không thiên vị, không "soi" ai. Người đóng góp mới đặc biệt trân trọng điều này: họ tự sửa lỗi cú pháp trong riêng tư trước khi reviewer thấy, thay vì bị chỉ ra công khai. Tự động hoá vì thế còn là một chiến lược *văn hoá*: nó hạ thấp rào cản tâm lý cho người mới đóng góp.

> **Nhận định:** Tự động hoá không thay thế review. Nó *bảo vệ* review bằng cách dọn sạch nhiễu, để mỗi giờ reviewer bỏ ra đều rơi vào phần chỉ con người làm được.

---

## 2. Các check CI cho tài liệu

Có ba check nền tảng mà gần như mọi đội docs-as-code nên có. Ta đi từ khái niệm chung tới CI cụ thể của repo này.

### 2.1 Ba nhóm check nền tảng

**Markdown lint (rà lỗi định dạng Markdown).** Một linter quét file `.md` và báo các vi phạm quy ước: heading nhảy từ `#` xuống `###` (bỏ cấp), dòng quá dài, list không nhất quán, thiếu dòng trắng quanh code block. Công cụ phổ biến là `markdownlint-cli2`. Lint giữ cho tài liệu *trông giống nhau* dù do mười người viết — sự nhất quán này quan trọng vì người đọc lướt theo cấu trúc, không đọc từng chữ.

**Link-checker (dò liên kết hỏng).** Một công cụ duyệt mọi link trong tài liệu và kiểm tra link đó còn sống không — cả link nội bộ (trỏ tới file khác trong repo) lẫn link ngoài (trỏ ra web). Công cụ phổ biến là `lychee`. Link hỏng là "lỗi thầm lặng" tệ nhất của tài liệu: nó không làm CI đỏ một cách hiển nhiên cho tới khi bạn bật check, và một người đọc gặp link 404 sẽ mất niềm tin vào *toàn bộ* tài liệu, không chỉ trang đó.

**Validate frontmatter (kiểm metadata đầu file).** Một script kiểm tra rằng mỗi tài liệu có đủ các trường metadata bắt buộc — ví dụ `title`, `status`, `date` — và rằng giá trị nằm trong tập cho phép (ví dụ `status` chỉ được là `draft`/`review`/`published`). Đây là check khiến tài liệu trở nên *truy vấn được*: khi mọi file đều có `status` hợp lệ, bạn có thể tự động liệt kê "tất cả tài liệu còn draft" mà không phải mở từng file.

### 2.2 CI thật của repo: `scripts/validate-skills.sh`

Repo `docs-as-code-kit` này có sẵn một check thực thi được. Nó không kiểm Markdown lint hay link (đó là phần bạn sẽ *thêm* ở bài tập), mà tập trung vào hai thứ cốt lõi của một Claude Code plugin (gói mở rộng): **manifest hợp lệ** và **mỗi skill có frontmatter đủ**.

Đây là logic thật của `scripts/validate-skills.sh`, diễn giải từng phần:

```bash
#!/usr/bin/env bash
set -euo pipefail   # dừng ngay khi có lỗi, biến chưa khai báo, hoặc pipe gãy
```

Dòng `set -euo pipefail` là một thói quen tốt: nó biến script thành "fail loud" (báo lỗi to rõ) thay vì âm thầm chạy tiếp với trạng thái sai.

**Bước 1 — kiểm manifest là JSON hợp lệ.** Script dùng `python3` để thử nạp hai file: `.claude-plugin/plugin.json` và `.claude-plugin/marketplace.json`. Nếu một file không phải JSON đúng cú pháp, `json.load` ném lỗi và script đặt cờ `fail=1`:

```bash
python3 -c "import json,sys; json.load(open('$ROOT/.claude-plugin/plugin.json'))" \
  && echo "  OK  .claude-plugin/plugin.json is valid JSON" \
  || { echo "  ERR .claude-plugin/plugin.json is not valid JSON"; fail=1; }
```

Nếu máy không có `python3`, script không *fail* mà chỉ in `WARN` và bỏ qua bước JSON — một lựa chọn thiết kế để script vẫn chạy được ở môi trường tối giản.

**Bước 2 — kiểm mỗi skill có `SKILL.md` với frontmatter.** Script lặp qua từng thư mục con trong `skills/`. Với mỗi skill, nó yêu cầu:

- Có file `SKILL.md`. Thiếu file → `ERR` + `fail=1`.
- File chứa dòng bắt đầu bằng `name:` (qua `grep -qE '^name:'`). Thiếu → `ERR`.
- File chứa dòng bắt đầu bằng `description:`. Thiếu → `ERR`.

Chỉ khi *cả hai* trường `name:` và `description:` cùng có, skill mới được in `OK`:

```bash
for skill_dir in "$ROOT"/skills/*/; do
  name="$(basename "$skill_dir")"
  md="$skill_dir/SKILL.md"
  if [ ! -f "$md" ]; then
    echo "  ERR skills/$name/ has no SKILL.md"; fail=1; continue
  fi
  if ! grep -qE '^name:' "$md"; then
    echo "  ERR skills/$name/SKILL.md missing 'name:' frontmatter"; fail=1
  fi
  ...
done
```

**Bước 3 — thoát với mã lỗi đúng.** Nếu cờ `fail` khác 0, script in `==> FAILED` và `exit 1`. Mã thoát khác 0 chính là tín hiệu để CI tô PR thành đỏ. Nếu mọi thứ sạch, script in `==> All checks passed` và thoát 0 (mặc định).

Hãy chú ý ba lựa chọn thiết kế đáng học từ script nhỏ này:

1. **Một cờ `fail` gom mọi lỗi.** Script không dừng ở lỗi đầu tiên (trừ thiếu hẳn `SKILL.md`); nó chạy hết để báo *tất cả* lỗi trong một lần. Người đóng góp sửa một lượt thay vì sửa-chạy-sửa-chạy.
2. **`WARN` ≠ `ERR`.** Thiếu `python3` chỉ là cảnh báo, không làm đỏ CI. Phân biệt rạch ròi giữa "không lý tưởng" và "không chấp nhận được" giúp CI không "kêu sói" quá mức.
3. **Thông điệp rõ đường dẫn.** Mỗi dòng `ERR` ghi rõ `skills/<name>/SKILL.md missing ...` — người sửa biết ngay file nào, thiếu gì, không phải dò mò.

Cùng quy luật đó áp dụng được cho tài liệu NovaApp: bạn có thể viết một script kiểm "mọi file trong `docs/` có `status` hợp lệ", gom lỗi vào một cờ, in đường dẫn rõ ràng, và `exit 1` khi có vi phạm.

---

## 3. GitHub Actions cho tài liệu

CI cần một *cái cò súng* — thứ tự động chạy script mỗi khi có thay đổi. Trong repo này, cò súng đó là **GitHub Actions** (dịch vụ tự động hoá tích hợp sẵn của GitHub), được định nghĩa ở `.github/workflows/validate.yml`.

### 3.1 Giải phẫu workflow thật

Đây là toàn bộ workflow `validate.yml` của repo, đọc từng khối:

```yaml
name: validate

on:
  pull_request:
  push:
    branches: [main]

jobs:
  validate-skills:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.x"
      - name: Validate plugin manifest + skills
        run: bash scripts/validate-skills.sh
```

**`name: validate`** — tên hiển thị của workflow trên tab Actions và trong dấu check ở mỗi PR.

**`on:`** — *khi nào* chạy. Workflow này kích hoạt ở hai sự kiện: `pull_request` (mỗi khi mở hoặc cập nhật một PR — đây là tuyến phòng thủ chính, chặn lỗi *trước* khi vào `main`), và `push` lên nhánh `main` (lưới an toàn lớp hai, bắt mọi thứ lọt qua, ví dụ commit hợp nhất). Đây là một mẫu rất phổ biến và đáng học: **chặn ở PR, soát lại ở main.**

**`jobs.validate-skills`** — một job (công việc) duy nhất tên `validate-skills`, chạy trên `ubuntu-latest` (máy ảo Ubuntu mới nhất do GitHub cấp).

**`steps:`** — ba bước tuần tự:

1. `actions/checkout@v4` — kéo mã nguồn repo về máy ảo. Không có bước này thì script không có gì để kiểm.
2. `actions/setup-python@v5` với `python-version: "3.x"` — cài Python 3 để bước kiểm JSON trong script chạy được (nhớ lại: thiếu `python3` thì script chỉ `WARN`, nên bước này đảm bảo CI *thực sự* validate JSON chứ không bỏ qua).
3. `run: bash scripts/validate-skills.sh` — chạy chính script ở Mục 2. Nếu script `exit 1`, bước này đỏ, job đỏ, và PR bị chặn merge (nếu bạn bật branch protection như đã học ở Lesson 4).

### 3.2 Vì sao mẫu này dễ mở rộng

Điểm đẹp của thiết kế này: **workflow chỉ gọi một script, không nhét logic kiểm vào YAML.** Khi muốn thêm Markdown lint hay link-check, bạn có hai lựa chọn sạch sẽ:

- **Thêm một bước mới** vào `steps:` (ví dụ một step chạy `lychee`), hoặc
- **Thêm logic vào trong `validate-skills.sh`** rồi để workflow gọi như cũ.

Cách thứ hai có một ưu điểm lớn: người đóng góp chạy được *đúng* check đó trên máy mình bằng một lệnh `bash scripts/validate-skills.sh` — không cần đẩy lên GitHub mới biết đỏ hay xanh. **CI chạy được tại máy** là một dấu hiệu của pipeline trưởng thành: nó rút ngắn vòng phản hồi từ "vài phút chờ Actions" xuống "vài giây tại terminal".

> **Mẹo thực hành:** Mỗi khi viết một check CI, hãy tự hỏi "người đóng góp chạy được nó tại máy không?". Nếu không, hãy gói nó thành một script gọi được cả hai nơi.

---

## 4. Docs site: khi nào và bằng gì

Cho tới giờ, tài liệu NovaApp sống dưới dạng file Markdown trong repo, đọc trực tiếp trên GitHub. Đó là **README-first** (ưu tiên README) — và với phần lớn đội, *đủ rồi*. Câu hỏi quan trọng không phải "site nào đẹp" mà là "đã đến lúc cần site chưa".

### 4.1 README-first → khi nào thêm site

Hãy ở lại README-first khi:

- Người đọc tài liệu **chủ yếu là người trong đội**, vốn đã quen đọc trên GitHub.
- Số lượng trang còn nhỏ (vài chục), điều hướng bằng cây thư mục `docs/` vẫn dễ.
- Bạn chưa cần search (tìm kiếm), preview riêng, hay giao diện cho người ngoài.

Cân nhắc **thêm một docs site** khi xuất hiện ít nhất hai trong các tín hiệu sau:

- **Người đọc ngoài đội** (đối tác tích hợp NovaApp, đội mini-app khác, hoặc người dùng cuối) cần đọc tài liệu nhưng không nên — hoặc không muốn — lội vào repo.
- Tài liệu **vượt ~50–100 trang** và người đọc bắt đầu "lạc" trong cây thư mục; bạn cần search và mục lục tự sinh.
- Bạn cần **giao diện song ngữ** (Việt chính, Anh phụ) trình bày gọn cho hai nhóm độc giả.
- Bạn muốn mỗi PR sinh một **preview URL** (đường dẫn xem thử) để reviewer thấy tài liệu *render thành trang* trước khi merge.

Nguyên tắc: **đừng dựng site vì nó "ngầu", hãy dựng khi README-first bắt đầu *đau*.** Một docs site là thêm một thứ phải bảo trì (build, deploy, cấu hình). Trì hoãn chi phí đó cho tới khi lợi ích rõ ràng.

### 4.2 Bảng quyết định generator

Khi đã quyết định cần site, chọn generator (công cụ sinh trang tĩnh) bằng bảng sau:

| Generator | Hợp khi | Ưu | Nhược / lưu ý |
|-----------|---------|-----|----------------|
| **Starlight** (trên Astro) | Đội muốn docs site "đủ tính năng" mặc định: search, i18n, sidebar tự sinh | Mặc định tốt, tích hợp Pagefind sẵn, cộng đồng mạnh | Cần biết chút hệ sinh thái Astro |
| **VitePress** | Đội đã quen Vue/Vite, muốn nhẹ và nhanh | Build nhanh, cấu hình tối giản, Markdown-centric | Tính năng ít hơn Starlight, i18n phải tự dựng nhiều hơn |
| **Tái dùng stack có sẵn** (Next.js, Docusaurus… nếu đội đã dùng) | Đội đã có một framework web và muốn docs nằm chung | Không thêm công nghệ mới, tận dụng kỹ năng sẵn có | Có thể "nặng" hơn nhu cầu thuần tài liệu |

**Cảnh báo quan trọng:** Một lựa chọn từng rất phổ biến là **MkDocs Material**. Tính tới **tháng 11/2025**, dự án này đã chuyển sang **maintenance mode** (chế độ chỉ bảo trì, không phát triển tính năng mới). Với một đội mới bắt đầu năm 2026, **không nên** chọn nó làm nền tảng mới — bạn sẽ xây trên một công cụ không còn tiến lên. Nếu đội đang *đã dùng* MkDocs Material và ổn định, không cần vội bỏ; nhưng với dự án mới (greenfield), hãy ưu tiên Starlight hoặc VitePress.

> **Nhận định:** Quyết định generator nên dựa vào *kỹ năng sẵn có của đội* nhiều hơn là *tính năng trên giấy*. Generator tốt nhất là cái đội bạn bảo trì được lâu dài, không phải cái có nhiều ngôi sao GitHub nhất.

---

## 5. Preview deploy, search, và song ngữ

Ba tính năng biến một docs site từ "đống file render ra HTML" thành một sản phẩm tài liệu thực thụ.

**Preview deploy (xem thử mỗi PR).** Khi cấu hình đúng, mỗi PR tài liệu tự build và xuất bản lên một **preview URL** tạm thời. Reviewer mở link, thấy trang *đúng như khi published*, kiểm cả định dạng lẫn nội dung — thay vì phải đọc Markdown thô và *tưởng tượng* nó render ra sao. Đây là sự nâng cấp lớn cho chất lượng review: nhiều lỗi (bảng vỡ, ảnh thiếu, link sai) chỉ lộ ra khi *nhìn thấy trang*. Các nền tảng như Cloudflare Pages, Netlify, hay Vercel cung cấp preview URL mỗi PR gần như tự động.

**Search với Pagefind.** **Pagefind** là một công cụ search tĩnh: nó chạy *sau khi build*, quét HTML đã sinh, và tạo một chỉ mục tìm kiếm nhỏ chạy hoàn toàn trong trình duyệt người đọc — không cần server search, không tốn chi phí vận hành. Với một super-app như NovaApp có tài liệu trải khắp nhiều mini-app, search là tính năng *người đọc dùng nhiều nhất*: họ gõ "huỷ Booking" và tới thẳng trang, thay vì lần mò sidebar. Starlight tích hợp Pagefind sẵn; với generator khác bạn thêm nó như một bước build.

**Site song ngữ (i18n — quốc tế hoá).** Tài liệu NovaApp đặt **tiếng Việt làm chính, tiếng Anh làm phụ**. Mẫu thực dụng nhất:

- Mỗi trang có hai phiên bản, ví dụ `cancel-policy.vi.md` và `cancel-policy.en.md`, hoặc đặt theo cây thư mục ngôn ngữ (`vi/`, `en/`).
- **Bản tiếng Việt là source of truth** *(nguồn sự thật)*; bản tiếng Anh dịch theo sau. Khi nội dung lệch, bản Việt thắng.
- Generator cung cấp một bộ chuyển ngôn ngữ (language switcher) để người đọc đổi qua lại.

Lưu ý quản trị: **đừng để bản dịch chặn xuất bản.** Nếu yêu cầu "phải có cả hai ngôn ngữ mới merge", tài liệu sẽ chậm và người viết nản. Thay vào đó, cho phép merge bản tiếng Việt trước, đánh dấu bản tiếng Anh là `status: draft` hoặc thiếu, và để CI *cảnh báo* (không chặn) khi một trang thiếu bản dịch. Repo này đã làm gương cho tinh thần đó: nó có cả `README.md` (Anh) lẫn `README.vi.md` (Việt) song song, không bắt buộc đồng bộ tức thì.

---

## 6. Kiến trúc tài liệu ở quy mô

Khi tài liệu nhỏ, bạn đặt file đâu cũng tìm thấy. Khi nó lớn — nhiều mini-app, nhiều người viết — **cấu trúc trở thành tính năng**. Hai khung tư duy giúp bạn không lạc.

### 6.1 README vs `docs/` vs dotfolder

Ba "tầng" lưu trữ với ba mục đích khác nhau:

| Vị trí | Cho ai | Chứa gì |
|--------|--------|---------|
| **README.md** (gốc repo/thư mục) | Người vừa đến | Cửa vào: dự án này là gì, cài/chạy thế nào, link tới phần sâu hơn. Ngắn, luôn cập nhật. |
| **`docs/`** | Người đọc nghiêm túc | Tài liệu đầy đủ, dài, có cấu trúc: hướng dẫn, tham chiếu, giải thích. Đây là "thân" tài liệu. |
| **dotfolder** (ví dụ `.adr/`, `.planning/`) | Đội / công cụ | Trạng thái nội bộ, quyết định kiến trúc, artefact tạm. Không phải nội dung cho người đọc cuối. |

Quy tắc gọn: **README là cửa, `docs/` là phòng, dotfolder là hậu trường.** Đừng nhồi cả tài liệu vào README (người đọc ngợp), cũng đừng để quyết định nội bộ rò vào `docs/` (người ngoài bối rối).

### 6.2 Khung Diátaxis

**Diátaxis** là một khung phân loại tài liệu thành **bốn loại** theo *nhu cầu của người đọc*, không theo *chủ đề*. Đây là công cụ chống lại căn bệnh phổ biến nhất của tài liệu lớn: trộn lẫn mọi thứ vào một trang khiến không ai dùng được.

| Loại | Người đọc đang | Câu hỏi họ hỏi | Ví dụ NovaApp |
|------|----------------|----------------|----------------|
| **Tutorial** (hướng dẫn từng bước) | Học, lần đầu | "Dẫn tôi đi từ đầu đến cuối" | "Tích hợp Payments vào mini-app đầu tiên của bạn" |
| **How-to** (cách làm một việc) | Đang làm, có mục tiêu cụ thể | "Làm sao để X?" | "Cách hoàn tiền một giao dịch Wallet" |
| **Reference** (tra cứu) | Đang tra, cần chính xác | "Tham số này nhận giá trị gì?" | "Bảng mã lỗi API Booking" |
| **Explanation** (giải thích, bối cảnh) | Muốn hiểu *vì sao* | "Tại sao thiết kế thế này?" | "Vì sao Rewards tách điểm khả dụng và điểm chờ" |

Sức mạnh của Diátaxis là **một câu hỏi đơn giản trước khi viết: người đọc trang này đang ở trạng thái nào trong bốn cái trên?** Nếu bạn thấy mình đang vừa dạy từng bước *vừa* liệt kê tham số *vừa* giải thích triết lý trong một trang — đó là dấu hiệu phải tách thành ba trang.

### 6.3 Tài liệu cho super-app nhiều mini-app

NovaApp có Payments, Booking, Wallet, Rewards — mỗi mini-app là một "sản phẩm con" với đội riêng. Mẫu kiến trúc tài liệu hiệu quả:

```
docs/
  platform/            # tài liệu dùng chung mọi mini-app (auth, design system, quy ước)
  payments/
    tutorials/  how-to/  reference/  explanation/
  booking/
    tutorials/  how-to/  reference/  explanation/
  wallet/    ...
  rewards/   ...
```

Hai nguyên tắc giữ cho cấu trúc này không vỡ ở quy mô:

1. **Mỗi mini-app sở hữu thư mục của mình** — đội Booking chịu trách nhiệm `docs/booking/`, không phải một "đội tài liệu trung tâm" làm hết. Phân quyền sở hữu (qua `CODEOWNERS` như đã học ở Lesson 4) để PR chạm `docs/booking/` tự động cần người Booking review.
2. **Cái gì dùng chung thì lên `docs/platform/`, một lần.** Quy ước auth, design system, cách gắn frontmatter — viết một chỗ, mọi mini-app trỏ tới. Tránh việc bốn mini-app chép bốn bản "cách xác thực" rồi lệch nhau theo thời gian.

---

## 7. Quản trị và rollout cho đội 20–40 người

Công cụ và cấu trúc là phần dễ. Phần khó là **đưa con người vào nếp** — và cố ép cả đội 30 người đổi cách làm cùng lúc gần như luôn thất bại. Hãy dùng phased adoption (triển khai theo giai đoạn).

### 7.1 Phased adoption (triển khai theo giai đoạn)

Một lộ trình bốn giai đoạn đã được kiểm chứng:

1. **Pilot (thí điểm)** — chọn *một* mini-app (ví dụ Payments) và 2–3 người nhiệt tình. Dựng repo docs, bật CI, viết vài tài liệu thật. Mục tiêu: chứng minh quy trình *chạy được* và có ví dụ sống để khoe.
2. **Champion (người dẫn dắt)** — những người pilot trở thành champion: họ kèm cặp mini-app tiếp theo, trả lời câu hỏi, sửa lỗi quy trình. Lan toả bằng *người*, không bằng email "từ nay tất cả phải dùng".
3. **Expand (mở rộng)** — đưa lần lượt các mini-app còn lại vào, mỗi đợt một-hai đội. Mỗi đợt rút kinh nghiệm, tinh chỉnh template và CI.
4. **Standardize (chuẩn hoá)** — khi đa số đã quen, mới *bắt buộc*: tài liệu đi cùng code trong PR, CI là điều kiện merge, template là mặc định. Bắt buộc *sau* khi đa số đã thấy giá trị, không phải trước.

### 7.2 Ownership (sở hữu)

Quy tắc một dòng: **mọi tài liệu phải có một chủ rõ ràng.** Tài liệu không chủ là tài liệu sẽ mục. Dùng `CODEOWNERS` để gắn mỗi thư mục mini-app với đội của nó; dùng frontmatter (`owner:` hoặc tương đương) để ghi chủ ở cấp file khi cần. Khi một trang thành lỗi thời, phải biết *gõ cửa ai*.

### 7.3 Metrics (chỉ số đo)

Bạn không quản được cái bạn không đo. Ba chỉ số đủ để theo sức khoẻ tài liệu một đội lớn:

| Metric | Đo cái gì | Cách đo (gợi ý) | Tín hiệu xấu |
|--------|-----------|------------------|---------------|
| **Coverage (độ phủ)** | Bao nhiêu % tính năng/mini-app có tài liệu | Đếm trang có frontmatter hợp lệ / tổng tính năng | Coverage giảm khi sản phẩm lớn lên |
| **Freshness (độ tươi)** | Tài liệu cập nhật gần đây không | Phân bố `date` / lần commit cuối mỗi file | Nhiều trang không đụng tới >6 tháng |
| **Contribution rate (tỉ lệ đóng góp)** | Bao nhiêu người *thực sự* viết docs | Số tác giả docs khác nhau / tháng | Chỉ 1–2 người gánh hết → rủi ro xe buýt |

Mẹo: hai trong ba metric này (coverage qua frontmatter, freshness qua `date`) **tự động hoá được** — chính nhờ kỷ luật frontmatter ở Lesson 2 và CI ở bài này. Một script đọc frontmatter mọi file trong `docs/` đã đủ vẽ ra coverage và freshness mà không cần ai nhập tay.

### 7.4 Failure modes (kiểu thất bại) thường gặp

Bốn cái bẫy phổ biến và cách tránh:

- **Doc drift (lệch tài liệu).** Code đổi, tài liệu không. *Tránh:* bắt tài liệu đi *cùng PR* với code (đã học ở Lesson 4); CI cảnh báo khi PR chạm code nhưng không chạm `docs/`.
- **CI quá nghiêm, "kêu sói".** Linter quá chặt khiến mọi PR đỏ vì lỗi vặt, người ta học cách *phớt lờ* CI. *Tránh:* bắt đầu lỏng (warn nhiều, block ít), siết dần khi đội quen — đúng tinh thần phased adoption.
- **Một người gánh hết.** Contribution rate cắm đầu xuống 1 người. *Tránh:* champion model, rotation review, và làm rào cản đóng góp thật thấp (CI chạy được tại máy, template rõ).
- **Site đẹp, nội dung rỗng.** Đội đổ công vào hạ tầng site mà quên viết. *Tránh:* README-first cho tới khi *đau*; ưu tiên nội dung trước hình thức.

---

## 🛠 Bài tập thực hành (Capstone)

Bài tập tổng kết của Track A gồm **hai phần**: một phần *kỹ thuật* (chạm vào CI thật), một phần *quản trị* (lập kế hoạch cho đội).

### Phần A — Thêm một CI check vào repo

Chọn **một** trong hai check để thêm vào một repo (có thể là bản fork của repo này, hoặc một repo tài liệu của riêng bạn):

**Lựa chọn A1 — Markdown lint:**

1. Thêm một bước vào `.github/workflows/validate.yml` chạy `markdownlint-cli2` trên thư mục `docs/`.
2. Chạy thử *tại máy* trước khi đẩy lên, để chắc nó bắt đúng lỗi bạn mong đợi (thử cố tình tạo một heading nhảy cấp).
3. Mở một PR và xác nhận check mới xuất hiện như một dấu trạng thái.

**Lựa chọn A2 — Link-checker:**

1. Thêm một bước chạy `lychee` quét link trong `docs/` và `README.md`.
2. Cố tình thêm một link hỏng, xác nhận CI báo đỏ; sửa lại, xác nhận CI xanh.
3. Ghi lại: check này nên *block* (chặn merge) hay chỉ *warn* (cảnh báo)? Vì sao? (Gợi ý: link ngoài đôi khi hỏng tạm thời ngoài tầm kiểm soát của bạn.)

**Tiêu chí đạt:** check chạy được *cả ở máy lẫn trên CI*, thông điệp lỗi rõ đường dẫn, và bạn giải thích được lựa chọn block/warn của mình.

### Phần B — Kế hoạch rollout 30 ngày cho một đội mini-app NovaApp

Giả sử bạn được giao đưa docs-as-code vào đội **Booking** của NovaApp (giả định ~25 người). Soạn một kế hoạch 30 ngày, mỗi tuần một mốc:

- **Tuần 1 — Pilot:** ai là 2–3 champion? Dựng repo docs + bật CI tối thiểu (manifest/frontmatter). Viết 3 tài liệu thật (gợi ý: 1 tutorial, 1 how-to, 1 reference theo Diátaxis).
- **Tuần 2 — Cấu trúc:** dựng cây `docs/booking/` theo Diátaxis; gắn `CODEOWNERS`; quyết định README-first hay thêm site (dùng bảng quyết định Mục 4).
- **Tuần 3 — Mở rộng:** kéo thêm 5–6 người viết; thêm một CI check (lint hoặc link); đặt baseline cho 3 metric (coverage/freshness/contribution).
- **Tuần 4 — Chuẩn hoá:** đề xuất quy tắc "docs đi cùng PR"; quyết định check nào block, check nào warn; viết một trang `docs/platform/` về quy ước chung.

**Tiêu chí đạt:** kế hoạch nêu rõ *ownership*, ít nhất *3 metric* với cách đo, và *2 failure mode* bạn dự phòng cùng cách tránh. Một trang là đủ — kế hoạch tốt là kế hoạch đội đọc xong làm được, không phải kế hoạch dài.

---

## Tóm tắt

- **Tự động hoá bảo vệ review**, không thay thế nó: đẩy lỗi máy-bắt-được sang CI để con người dồn sức cho phán đoán.
- Ba check nền tảng: **Markdown lint, link-checker, validate frontmatter**. CI thật của repo — `scripts/validate-skills.sh` — kiểm manifest JSON + frontmatter `name:`/`description:` của mỗi skill, gom lỗi vào một cờ và `exit 1` khi đỏ.
- **GitHub Actions** (`.github/workflows/validate.yml`) là cò súng: chạy ở `pull_request` (chặn ở PR) và `push` lên `main` (soát lại), chỉ gọi một script — nên dễ chạy lại tại máy và dễ mở rộng.
- **README-first cho tới khi *đau***; chỉ thêm docs site khi có người đọc ngoài đội, tài liệu quá lớn, hoặc cần search/preview. Chọn **Starlight** hoặc **VitePress**; tránh **MkDocs Material** cho dự án mới (maintenance mode từ 11/2025).
- **Preview deploy + Pagefind (search tĩnh) + i18n song ngữ** (Việt chính, Anh phụ — đừng để bản dịch chặn xuất bản) biến file thành sản phẩm tài liệu.
- Kiến trúc ở quy mô: **README/`docs/`/dotfolder** + khung **Diátaxis** (tutorial/how-to/reference/explanation) + mỗi mini-app sở hữu thư mục của mình, dùng chung lên `docs/platform/`.
- Rollout cho đội lớn: **phased adoption** (pilot → champion → expand → standardize), ownership rõ ràng, ba metric (coverage/freshness/contribution rate), và phòng bốn failure mode (doc drift, CI kêu sói, một người gánh, site rỗng).

---

## Đọc tiếp

Đây là **bài cuối của Track A — Fundamentals**. Qua năm bài, bạn đã đi trọn một vòng: *vì sao* docs-as-code (Lesson 1) → viết bằng Markdown (Lesson 2) → kiến trúc & traceability (Lesson 3) → Git & pull request (Lesson 4) → tự động hoá & mở rộng quy mô (Lesson 5). Bạn giờ có đủ nền tảng để đưa một đội thật vào nếp docs-as-code.

**Sắp ra mắt — Track B: Agentic Workflow (luồng làm việc cùng trợ lý AI).** Track B sẽ dạy cách dùng các trợ lý AI (như Claude Code) để *sinh, rà soát, và bảo trì* tài liệu ở quy mô — biến những việc lặp lại (sinh nháp từ template, kiểm tính nhất quán, đề xuất sửa) thành tự động có người giám sát. Nếu Track A dạy bạn *hạ tầng*, Track B dạy bạn *đòn bẩy*.

Trong lúc chờ Track B, hãy khám phá hai phần thực hành sẵn có trong repo:

- **`skills/`** — chứa skill `docs-as-code-intro`, một ví dụ sống về cách đóng gói tri thức docs-as-code thành một skill mà trợ lý AI gọi được. Đây cũng chính là loại artefact mà `scripts/validate-skills.sh` kiểm trong bài này.
- **`templates/product-docs/`** — bộ template tài liệu sản phẩm đầy đủ theo dòng chảy 00-discovery → 01-product → 02-requirements → 03-design → 04-delivery, kèm `traceability/`. Hãy mở `templates/product-docs/README.md` và thử áp một mini-app NovaApp giả định vào bộ template này để thấy traceability ở Lesson 3 thành hình.
