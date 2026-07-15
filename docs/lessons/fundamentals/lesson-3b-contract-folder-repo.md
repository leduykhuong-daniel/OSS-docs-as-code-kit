---
title: "Lesson 3B — Contract: Hợp đồng API giữa các đội"
track: fundamentals
lesson: "3B"
status: published
date: "2026-06-02"
est_pages: 6
language: vi
duration: 60 min
trace_id: FR-001
---

# Lesson 3B — Contract: Hợp đồng API giữa các đội

> Lesson 3A dạy bạn tổ chức tài liệu *bên trong* một mini-app (chuỗi BRD→Test). Bài này dạy bạn loại tài liệu sống *giữa* các đội: **contract** *(hợp đồng API)*. Đây là tài liệu quan trọng nhất — và nguy hiểm nhất — của một hệ nhiều đội: đúng chỗ "sự cố Minh" ở Lesson 1 xảy ra.
> 📖 Thuật ngữ tiếng Anh: xem [docs/GLOSSARY.md](../../GLOSSARY.md).

<p align="center">
  <img src="../../../assets/lesson-3b.webp" alt="Tóm tắt Lesson 3B: contract là gì (versioned, reviewed, CI-checked, sống cạnh code), 3 loại ranh giới có contract, anatomy một contract (frontmatter + thân), folder/repo layout, versioning semver, vòng đời draft → removed" width="820">
  <br>
  <sub><em>Tóm tắt Lesson 3B dạng infographic — nội dung chữ đầy đủ bên dưới</em></sub>
</p>

---

## Mục tiêu học tập

Sau bài này, bạn sẽ:

- Hiểu **contract** là gì và vì sao nó là một artifact docs-as-code đúng nghĩa.
- Đọc + viết được **anatomy** *(giải phẫu — các phần)* của một contract: frontmatter, request, response, lỗi, migration.
- Quyết định được **contract sống ở đâu**: layout thư mục `contracts/` và đặt trong monorepo hay repo riêng.
- Nắm **versioning** *(đánh phiên bản)* contract: breaking vs non-breaking, v1/v2 song song, hạn migration.
- Hiểu **vòng đời** một contract: draft → review → active → deprecated → removed.

---

## 1. Contract là gì

Nhớ lại Lesson 1: đội nền tảng thêm trường bắt buộc `reason` vào API hoàn tiền, sửa code, nhưng tài liệu trên wiki *không ai đụng*. Minh (đội Booking) đọc tài liệu cũ, gọi thiếu `reason`, cả cuối tuần khách không nhận được tiền hoàn.

Câu hỏi gốc: **vì sao tài liệu API lại sống tách rời code API?** Câu trả lời của các hệ nhiều đội là một artifact tên **contract**.

Một **contract** mô tả **giao kèo của một API giữa bên cung cấp (provider) và bên tiêu dùng (consumer)**: endpoint nào, nhận trường gì, trường nào bắt buộc, trả về gì, lỗi ra sao. Nó *chính là* "tài liệu API" — nhưng được nâng thành artifact docs-as-code:

- **Versioned** — có phiên bản, lưu trong Git, không phải trang wiki bị ghi đè im lặng.
- **Reviewed** — mọi thay đổi đi qua pull request; consumer được mời xem.
- **CI-checked** — máy kiểm code provider có *thực sự* khớp contract không.
- **Sống cạnh code** — file contract nằm cùng kho với code.

> 💡 **Một câu để nhớ:** Trong một dự án đơn lẻ, contract *ẩn* — code tự gọi nhau. Khi nhiều đội, contract phải **hiện ra thành tài liệu** — vì hai đội không đọc code của nhau, họ đọc **contract** của nhau.

**Ba loại ranh giới có contract** (xem sâu ở Lesson 6 §3.1):

| # | Ranh giới | Ví dụ |
|---|-----------|-------|
| ① | Shell ↔ mini-app | host contract: vòng đời, token, điều hướng |
| ② | **Mini-app ↔ back-end / BFF** | API nghiệp vụ — *(refund, payment...)* — **phổ biến nhất** |
| ③ | Mini-app ↔ mini-app trực tiếp | hiếm, nên tránh (coupling chặt) |

Bài này dùng **contract loại ②** làm ví dụ xuyên suốt: API hoàn tiền do **BFF** *(Backend-for-Frontend — cổng API back-end dùng chung)* cung cấp, các mini-app Booking + Wallet tiêu dùng.

---

## 2. Anatomy một contract

Một contract tốt có hai phần: **frontmatter** *(metadata máy đọc được)* và **thân** *(mô tả người đọc)*. Đây là contract `bff-refund` (rút gọn) — bản đầy đủ ở [`examples/nova-superapp/contracts/bff-refund.contract.md`](../../../examples/nova-superapp/contracts/bff-refund.contract.md):

```markdown
---
id: CONTRACT-bff-refund
version: 2.0.0                 # semver — xem §4
status: active                 # draft | active | deprecated
provider: bff                  # ai cung cấp
consumers: [booking, wallet]   # ai tiêu dùng — dùng cho CODEOWNERS (Lesson 4)
supersedes: 1.0.0
traceability:
  upstream: [FR-001-refund-reason, BRD-001-refund-compliance]
updated: "2026-06-02"
---

# Contract — Refund API (v2)

## Endpoint
`POST /refunds`

## Request — các trường
| Trường     | Kiểu   | Bắt buộc | Ghi chú |
|------------|--------|----------|---------|
| `order_id` | string | ✅ có     | Mã đơn cần hoàn tiền |
| `amount`   | number | ✅ có     | Số tiền hoàn |
| `reason`   | string | ✅ **CÓ** | **MỚI ở v2.** Lý do (tuân thủ quy định). |

> ⚠️ **Breaking change so với v1:** `reason` từ *không tồn tại* → *bắt buộc*.
> Consumer chưa gửi `reason` sẽ nhận `400 Bad Request`.

## Response — lỗi
| Mã    | Khi nào | Consumer phải làm gì |
|-------|---------|----------------------|
| `400` | Thiếu `reason` | Hiển thị lỗi, **không** nuốt im lặng |
| `409` | Đơn đã hoàn | Báo "đã hoàn", không thử lại |

## Migration
Consumer dùng v1 phải thêm `reason` trước `2026-07-01`. Sau đó v1 bị gỡ.
```

Năm phần *bắt buộc* của mọi contract:

1. **Định danh + phiên bản** (`id`, `version`, `status`) — để truy vết và versioning.
2. **Provider + consumers** — *ai cung cấp, ai phụ thuộc*. Đây là phần biến contract thành công cụ phối hợp: danh sách `consumers` dùng để tự gán reviewer (Lesson 4) và tính "ai phải migrate" (Lesson 6).
3. **Request** — bảng trường, **đánh dấu rõ trường bắt buộc**. Đây là chỗ sự cố Minh xảy ra: thiếu một dấu "bắt buộc".
4. **Response + lỗi** — gồm bảng mã lỗi và *consumer phải làm gì*. Dặn "không nuốt lỗi im lặng" chính là vá cái bẫy của Booking.
5. **Migration** — khi đổi breaking, ghi hạn để consumer kịp chuyển.

> 📌 **Nguyên tắc một dòng:** contract mô tả **giao kèo**, không mô tả **cách hiện thực**. Nó nói "gửi gì, nhận gì, lỗi gì" — *không* nói provider lưu dữ liệu thế nào. Nhờ vậy provider đổi code tự do, miễn giữ đúng giao kèo.

---

## 3. Contract sống ở đâu — folder & repo

Đây là phần trọng tâm của bài. Một contract chỉ phát huy tác dụng nếu **dễ tìm** và **sống cạnh code**. Hai câu hỏi: *layout thư mục nào* và *đặt trong repo nào*.

### 3.1 Layout thư mục `contracts/`

Mọi contract sống trong một thư mục `contracts/` ở gốc — **tách khỏi mini-app** vì nó là *ranh giới giữa các đội*, không thuộc một đội. Có hai cách bố trí:

**Cách A — phẳng** (khi mới bắt đầu, ít contract):

```
contracts/
├── README.md                       # quy ước + vòng đời
├── shell-to-miniapp.contract.md    # shell ↔ mini-app
└── bff-refund.contract.md          # mini-app ↔ BFF (gồm version history trong file)
```

**Cách B — subfolder theo provider** (khi nhiều contract + nhiều phiên bản):

```
contracts/
├── README.md
├── shell-host/
│   └── navigation-v1.md
└── bff/                            # các API do BFF cung cấp
    ├── refund-v1.md                # giữ bản cũ để đối chiếu
    └── refund-v2.md                # phiên bản mới
```

| Tiêu chí | A — phẳng | B — subfolder |
|----------|-----------|----------------|
| Số contract ít (<10) | ✅ Gọn, dễ thấy hết | ⚠️ Thừa tầng |
| Nhiều phiên bản song song | ⚠️ Version dồn trong 1 file | ✅ v1/v2 cạnh nhau, dễ so |
| Gán `CODEOWNERS` theo provider | ⚠️ Theo từng file | ✅ Theo cả thư mục provider |

> 💡 **Quy ước đặt tên:** `<provider>-<tên-api>.contract.md` (cách A) hoặc `contracts/<provider>/<tên-api>-v<N>.md` (cách B). Tên file *nói rõ provider* để mở thư mục là biết ai sở hữu.

> 📌 Bắt đầu **phẳng**, tách **subfolder** khi số contract và số phiên bản tăng. Đây là quyết định **đảo ngược được** — đừng cân nhắc quá lâu lúc đầu. (Repo ví dụ dùng cách A; Lesson 6 §2.1 vẽ cách B.)

### 3.2 Đặt contract trong repo nào

Câu hỏi lớn hơn: contract sống cùng kho với code (**monorepo**) hay tách kho riêng?

| | **Trong monorepo** (cạnh code) | **Repo contract riêng** |
|---|--------------------------------|--------------------------|
| Đổi contract + code **cùng một PR** | ✅ Tự nhiên — một PR đụng cả hai | ⚠️ Hai PR ở hai kho, dễ lệch |
| Một nguồn chân lý (SSOT) cho nhiều repo consumer | ⚠️ Consumer ở repo khác phải tham chiếu chéo | ✅ Mọi repo trỏ về một kho contract |
| Phù hợp khi | Đội vừa, code + contract chung kho | Rất nhiều repo độc lập cùng dùng chung API |

**Khuyến nghị mặc định: để contract trong monorepo, cạnh code provider.** Lý do nằm ở trái tim của khóa: quy tắc **"docs + code trong cùng PR"** (Lesson 4) là tuyến phòng thủ chính chống doc drift — và monorepo làm nó *tự nhiên*. Đúng cái mà sự cố Minh thiếu: khi đổi contract ở một nơi và đổi code ở nơi khác là *hai việc rời*, "việc thứ hai bị quên" là chuyện sớm muộn.

> ⚠️ Chỉ tách **repo contract riêng** khi bạn thật sự có *nhiều repo độc lập* cùng tiêu dùng một API và cần một địa chỉ duy nhất để trỏ về. Khi đó, đánh đổi: bạn được SSOT tập trung, nhưng mất sự "cùng-PR" và phải có công cụ đồng bộ phiên bản.

> 💡 **Dù đặt ở đâu, contract là source of truth:** tài liệu provider và tài liệu consumer **đều trỏ về contract**, không bản nào tự mô tả lại danh sách trường. Trong ví dụ, cả `bff/docs/refund-api.md` (provider) lẫn `booking/docs/refund-integration.md` (consumer) đều dặn "nếu file này lệch contract, **contract thắng**".

---

## 4. Versioning — đổi contract mà không làm vỡ ai

Contract không bất biến — nó tiến hóa. Nhưng tiến hóa *có kỷ luật*, bằng **semver** *(semantic versioning — đánh số `MAJOR.MINOR.PATCH`)*. Có **hai loại thay đổi**, xử lý khác hẳn nhau:

| Loại | Ví dụ | Consumer cũ | Cách xử lý |
|------|-------|-------------|------------|
| **Non-breaking** *(không phá vỡ)* | thêm trường *optional*, thêm mã lỗi mới | vẫn chạy | **bump minor** (2.0 → 2.1), cùng file, ghi changelog |
| **Breaking** *(phá vỡ)* | thêm trường *bắt buộc*, đổi kiểu, gỡ endpoint | sẽ *vỡ* | **phiên bản mới** (v1 → v2), bản cũ `deprecated` + **hạn migration** |

> 📌 **Quy tắc vàng:** **thêm trường bắt buộc luôn là breaking change.** Đây chính xác là cái đội nền tảng ở Lesson 1 đã làm mà *không coi là breaking* — họ xử lý `reason` như sửa đổi nội bộ. Versioning buộc bạn gọi đúng tên nó và kích hoạt quy trình thông báo.

Khi breaking, **giữ cả hai phiên bản một thời gian**:

```
contracts/bff/
├── refund-v1.md   # status: deprecated, hạn gỡ 2026-07-01
└── refund-v2.md   # status: active, reason bắt buộc
```

Consumer đọc v2 để biết phải đổi gì; v1 vẫn còn để hệ thống đang chạy không gãy ngay. Tới hạn migration, khi không còn consumer nào dùng v1 (tra bằng ma trận traceability, Lesson 6), mới gỡ v1.

---

## 5. Vòng đời một contract

Mỗi contract đi qua các trạng thái rõ ràng — ghi trong trường `status:`:

```mermaid
flowchart LR
    DRAFT["draft<br/>(provider đề xuất)"] --> REVIEW["review<br/>(consumer góp ý qua PR)"]
    REVIEW --> ACTIVE["active<br/>(đã merge, code phải khớp)"]
    ACTIVE --> CHANGE{"cần đổi?"}
    CHANGE -- "non-breaking" --> MINOR["bump minor<br/>(cùng file)"]
    CHANGE -- "breaking" --> MAJOR["version mới<br/>v cũ → deprecated"]
    MINOR --> ACTIVE
    MAJOR --> DEPRECATED["deprecated<br/>(có hạn gỡ)"]
    DEPRECATED --> REMOVED["removed<br/>(sau hạn migration)"]
```

- **draft** — provider phác thảo, chưa ai phải tuân.
- **review** — mở PR, consumer được mời góp ý *trước khi* contract thành sự thật (Lesson 4).
- **active** — đã merge; từ đây code provider *phải* khớp, CI canh (Lesson 5–6).
- **deprecated** — có bản mới thay; kèm **hạn gỡ** để consumer kịp migrate.
- **removed** — gỡ sau hạn, khi không còn consumer nào dùng.

> 💡 Khác biệt sống còn với wiki của Minh: mỗi bước trên là **một commit, một PR, một lượt review**. Contract *không thể đổi âm thầm* — đó là toàn bộ lý do nó tồn tại.

---

## 🛠 Bài tập thực hành

**Phần A — Viết một contract.**
Copy thư mục [`templates/product-docs/contracts/`](../../../templates/product-docs/contracts/) (`_TEMPLATE-contract.md`) cho một API *chạm ranh giới hai đội* trong một super-app giả định của bạn (ví dụ một API "đặt chỗ" mà mini-app Loyalty cần gọi). Điền đủ 5 phần bắt buộc (§2): định danh + version, provider + consumers, request (đánh dấu trường bắt buộc), response + lỗi, migration.

**Phần B — Quyết định folder & repo.**
Viết 3–4 câu: bạn đặt contract đó theo layout **phẳng** hay **subfolder** (§3.1), và trong **monorepo** hay **repo riêng** (§3.2)? Cite ít nhất một tiêu chí từ bảng trade-off cho mỗi lựa chọn.

**Phần C — Mô phỏng một breaking change.**
Giả sử 3 tháng sau bạn phải thêm một trường *bắt buộc* mới. Viết: (a) version mới là bao nhiêu, (b) bạn xử lý bản cũ thế nào, (c) hạn migration bạn đặt và vì sao.

> **Tiêu chí hoàn thành:** một người khác đọc contract của bạn và biết ngay *trường nào bắt buộc*, *gọi sai thì lỗi gì*, và *nếu đang dùng bản cũ thì phải làm gì trước khi nào*. Nếu họ trả lời được ba câu đó, contract của bạn đã làm đúng việc của nó.

---

## Tóm tắt

- **Contract** = tài liệu giao kèo API giữa provider và consumer, được versioned + reviewed + CI-checked + sống cạnh code. Là tài liệu *bắt buộc hiện ra* khi nhiều đội.
- **Anatomy** 5 phần: định danh+version · provider+consumers · request (đánh dấu trường bắt buộc) · response+lỗi · migration. Contract mô tả *giao kèo*, không mô tả *hiện thực*.
- **Folder:** `contracts/` ở gốc; **phẳng** lúc đầu, **subfolder-theo-provider** khi nhiều. Tên file nói rõ provider.
- **Repo:** mặc định **monorepo cạnh code** (để "docs+code cùng PR" tự nhiên); chỉ tách repo riêng khi nhiều repo độc lập cùng dùng. Dù ở đâu, **contract là source of truth** — provider + consumer đều trỏ về.
- **Versioning:** thêm trường bắt buộc *luôn* là breaking → version mới + bản cũ deprecated + hạn migration. Non-breaking → bump minor.
- **Vòng đời:** draft → review → active → deprecated → removed, mỗi bước là một PR.

---

## Đọc tiếp

- **Lesson 4 — Git & Pull Request:** cách contract đi qua **review xuyên đội** — `CODEOWNERS` tự gán consumer vào PR khi provider đổi contract.
- **Lesson 6 — Capstone:** contract-first ở **quy mô super-app** — BFF, contract CI test ("code có khớp contract không"), và cột Contract trong ma trận traceability.
- **Thử ngay:** mở [`examples/nova-superapp/contracts/bff-refund.contract.md`](../../../examples/nova-superapp/contracts/bff-refund.contract.md) — một contract thật, đã điền đủ, để đối chiếu với mẫu.
