---
title: "Lesson 3A — Kiến trúc tài liệu sản phẩm & Traceability"
track: fundamentals
lesson: "3A"
status: published
date: "2026-06-02"
est_pages: 8
language: vi
duration: 60 min
trace_id: BR-001
---

# Lesson 3A — Kiến trúc tài liệu sản phẩm & Traceability

> Học cách tổ chức tài liệu sản phẩm thành một kiến trúc có đánh số, có thể truy vết (traceability) từ nhu cầu kinh doanh tới test case — để không sót yêu cầu và onboard người mới nhanh hơn.
>
> 📖 Thuật ngữ tiếng Anh trong bài được giải thích ở [docs/GLOSSARY.md](../../GLOSSARY.md).

<p align="center">
  <img src="../../../assets/lesson-3a.webp" alt="Tóm tắt Lesson 3A: chuỗi tài liệu BRD → PRD → FR/NFR → Epic → Story → Test, kiến trúc thư mục 00→04, traceability upstream/downstream/informed-by, ma trận truy vết, ví dụ xuyên suốt Payments QR" width="820">
  <br>
  <sub><em>Tóm tắt Lesson 3A dạng infographic — nội dung chữ đầy đủ bên dưới</em></sub>
</p>

## Mục tiêu học tập

Sau bài học này, bạn sẽ:

1. Giải thích được **vì sao** một tập file Markdown rời rạc không đủ, và kiến trúc tài liệu giải quyết vấn đề gì.
2. Mô tả được chuỗi tài liệu **BRD → PRD → FR/NFR → Epic → User Story → Test**, mỗi tầng trả lời câu hỏi nào.
3. Đi qua được kiến trúc thật trong `templates/product-docs/`: cách đánh số `00 → 04`, mỗi thư mục chứa gì, vai trò ai sở hữu.
4. Hiểu khái niệm **traceability** (truy vết): liên kết upstream (ngược) và downstream (xuôi), và vai trò của ma trận truy vết.
5. Theo dõi được MỘT chuỗi hoàn chỉnh cho **mini-app** *(ứng dụng con chạy bên trong shell)* **Payments** của **super-app** *(siêu ứng dụng)* hư cấu **NovaApp**.
6. Áp dụng kiến trúc cho bối cảnh super-app: tài liệu **shell** *(vỏ ứng dụng chứa các mini-app)*, tài liệu per-mini-app, tài liệu nền tảng dùng chung.

---

## 1. Vì sao cần một kiến trúc, không chỉ vài file Markdown

Khi một dự án mới bắt đầu, tài liệu thường sinh ra một cách tự phát. Một người viết `requirements.md`, người khác tạo `notes-meeting.md`, rồi `spec-v2-final-REAL.md`. Sáu tháng sau, không ai biết tài liệu nào là chính thức, yêu cầu nào đã được lập trình, hay vì sao một tính năng lại tồn tại.

Vấn đề không phải Markdown. Markdown rất tốt — gọn, dễ đọc, lưu được trong Git. Vấn đề là **thiếu cấu trúc và thiếu liên kết**. Một kiến trúc tài liệu (documentation architecture) giải quyết ba nỗi đau cụ thể:

- **Truy được nguồn gốc (traceability — truy vết).** Khi một lập trình viên hỏi "tại sao chúng ta build cái màn hình thanh toán này?", bạn cần lần ngược từ dòng code → user story → yêu cầu → tài liệu nghiệp vụ gốc. Nếu mỗi tầng không link tới tầng trên, câu trả lời biến mất theo trí nhớ của người đã nghỉ việc.

- **Không sót yêu cầu.** Một super-app có hàng trăm yêu cầu. Không có cấu trúc, dễ có yêu cầu "rơi" giữa khe — được nhắc trong một cuộc họp, không bao giờ thành story, không bao giờ được test. Kiến trúc cộng với ma trận truy vết biến "sót yêu cầu" thành một ô trống nhìn thấy được trên bảng, thay vì một lỗ hổng vô hình.

- **Onboard nhanh.** Một người mới mở thư mục `product-docs/`, thấy các thư mục đánh số `00 → 04`, và lập tức hiểu dòng chảy: bắt đầu từ discovery, kết thúc ở delivery. Mỗi thư mục có một `README.md` tự mô tả vai trò. Không cần ai giải thích miệng.

Hãy nghĩ về kiến trúc tài liệu giống như **hệ thống số nhà của một thành phố**. Bạn có thể đặt mỗi căn nhà một cái tên ngẫu nhiên ("nhà của chú Ba"). Nhưng khi thành phố lớn lên, bạn cần số nhà có thứ tự để bất kỳ ai cũng tìm được đường — kể cả người chưa từng tới. `00-discovery`, `01-product`, `02-requirements` chính là số nhà của tài liệu.

---

## 2. Chuỗi tài liệu: từ "Tại sao" đến "Đã kiểm chứng"

Trái tim của kiến trúc là một chuỗi tuyến tính. Mỗi tầng trả lời một câu hỏi khác nhau, và mỗi tầng được dẫn xuất (derive) từ tầng trước nó. Đây là chuỗi đúng như định nghĩa trong repo:

```
BRD → PRD → FR / NFR → Epic → User Story → Test
```

Bảng dưới ánh xạ mỗi tầng tới câu hỏi nó trả lời, viết tắt nghĩa là gì, và ai là người sở hữu (owner) theo chính các `README.md` trong template:

| Tầng | Viết tắt của | Trả lời câu hỏi | Owner |
|------|--------------|-----------------|-------|
| **BRD** | Business Requirements Document (tài liệu yêu cầu nghiệp vụ) | **Why** — Tại sao build? Vấn đề kinh doanh là gì? | Business Analyst |
| **PRD** | Product Requirements Document (tài liệu yêu cầu sản phẩm) | **What** — Sản phẩm nào giải quyết vấn đề đó? | Product Manager |
| **FR** | Functional Requirement (yêu cầu chức năng) | **Exactly-what** — Hệ thống phải làm chính xác hành vi gì? | Business Analyst |
| **NFR** | Non-Functional Requirement (yêu cầu phi chức năng) | **How-well** — Phải đạt thuộc tính chất lượng nào (hiệu năng, bảo mật)? | Tech Lead / Architect |
| **Epic** | Epic (khối công việc lớn) | **How-grouped** — Công việc được nhóm thế nào để cùng đạt một kết quả? | Product Manager / Delivery Lead |
| **User Story** | User Story (câu chuyện người dùng) | **Build** — Lát chức năng nhỏ nào team sẽ build trong một vòng lặp? | Product Manager / Delivery Lead |
| **Test** | Test Plan / Test Case (kế hoạch / ca kiểm thử) | **Verify** — Làm sao chứng minh nó chạy đúng? | QA |

Cách đọc nhanh: **Why → What → exactly-what → how-well → build → verify.** Mỗi mũi tên trong chuỗi là một bước "dẫn xuất". PRD không sinh ra từ hư không — nó trả lời một BRD. FR không sinh ra tùy hứng — nó cụ thể hóa một yêu cầu trong PRD. Test không tồn tại độc lập — nó kiểm chứng một FR/NFR hay một story.

Một chi tiết quan trọng: **thiết kế (Design) không nằm trên đường thẳng của chuỗi.** Architecture và ADR (Architecture Decision Record — bản ghi quyết định kiến trúc) không phải một "bước" giữa requirement và delivery. Chúng là tầng **cắt ngang (cross-cutting)** — chúng *thông tin cho* (inform) Epic và Story chứ không chặn dòng chảy tuyến tính. Tương tự, `research` *nuôi* (feed) BRD, và `ux` *thông tin cho* Story. Ta sẽ thấy rõ điều này ở sơ đồ phần 4.

---

## 3. Đi qua `templates/product-docs/`

Bây giờ hãy mở kiến trúc thật. Cây thư mục dưới đây là **chính xác** những gì có trong `templates/product-docs/` của repo — bạn copy nguyên khối này vào `docs/` của dự án mình:

```
product-docs/
├── 00-discovery/        # Tại sao build? Nhu cầu nghiệp vụ thô + nghiên cứu.
│   ├── brd/             # Business Requirements Documents
│   └── research/        # Nghiên cứu người dùng / thị trường nuôi discovery
├── 01-product/          # Sản phẩm nào? Brief, PRD, roadmap.
│   ├── product-brief/   # Khung sản phẩm một trang trước khi viết PRD đầy đủ
│   ├── prd/             # Product Requirements Documents
│   └── roadmap/         # Lịch trình: cái gì ship khi nào
├── 02-requirements/     # Yêu cầu chính xác dẫn xuất từ PRD.
│   ├── functional/      # Functional Requirements (hành vi hệ thống phải có)
│   └── non-functional/  # Non-Functional Requirements (hiệu năng, bảo mật...)
├── 03-design/           # Build thế nào? Architecture, quyết định, UX.
│   ├── architecture/    # Tài liệu kiến trúc hệ thống / giải pháp
│   ├── adr/             # Architecture Decision Records
│   └── ux/              # Luồng UX, wireframe, đặc tả tương tác
├── 04-delivery/         # Công việc được chia nhỏ và kiểm chứng thế nào?
│   ├── epics/           # Khối công việc lớn nhóm các story liên quan
│   ├── stories/         # User stories — đơn vị bàn giao
│   └── test-plans/      # Kế hoạch và ca kiểm thử
└── traceability/        # Ma trận đầu-cuối liên kết mọi tầng
```

### Vì sao đánh số `00 → 04`

Tiền tố số không phải để trang trí. Chúng **mã hoá dòng chảy SDLC** (Software Development Life Cycle — vòng đời phát triển phần mềm). Nhờ đó các thư mục tự sắp xếp đúng thứ tự vòng đời, dù bạn nhìn trên đĩa, trong IDE hay trên GitHub:

| Tiền tố | Giai đoạn | Câu hỏi |
|---------|-----------|---------|
| `00` | Discovery (khám phá) | Tại sao build? |
| `01` | Product (sản phẩm) | Sản phẩm nào giải quyết? |
| `02` | Requirements (yêu cầu) | Phải làm chính xác gì? |
| `03` | Design (thiết kế) | Build thế nào? |
| `04` | Delivery (bàn giao) | Build và kiểm chứng thế nào? |
| `traceability/` | Cắt ngang | Mọi thứ liên kết đầu-cuối ra sao? |

Repo cố tình **dành chỗ tới `05`** để team có thể chèn thêm một giai đoạn (ví dụ `05-operations/`) mà không phải đánh số lại các thư mục cũ. Đây là một nguyên tắc nhỏ nhưng quan trọng: đánh số có dư địa, tránh "đổi số hàng loạt" về sau.

### Mỗi thư mục tự mô tả vai trò

Mỗi thư mục con đều có một `README.md` riêng nêu sáu điều: **vai trò**, **chứa gì**, **quy ước đặt tên**, **liên kết traceability** (upstream/downstream), **template** để copy, và **owner**. Ví dụ, `00-discovery/brd/README.md` quy định:

- **Vai trò:** nêu vấn đề kinh doanh, mục tiêu và phạm vi bằng ngôn ngữ nghiệp vụ, *trước* khi thiết kế giải pháp.
- **Đặt tên:** `BRD-001-short-slug.md` — ví dụ `BRD-001-novaapp-payments-qr.md`.
- **Upstream:** chiến lược kinh doanh, yêu cầu của bên liên quan, nghiên cứu trong `../research/`.
- **Downstream:** nuôi một hoặc nhiều PRD trong `../../01-product/prd/`.
- **Owner:** Business Analyst.

Nhờ vậy, kiến trúc **tự giải thích chính nó**. Bạn không cần một wiki riêng để mô tả cách dùng tài liệu — cách dùng nằm ngay trong tài liệu. Mỗi thư mục cũng có file `_TEMPLATE-*.md`: bạn copy nó, đổi tên theo quy ước, rồi điền vào chỗ trống. Template đã có sẵn YAML frontmatter với khối `traceability:` để bạn khai báo link ngược/xuôi ngay từ đầu.

---

## 4. Traceability — truy vết upstream và downstream

**Traceability** là ý tưởng cốt lõi: *mỗi artifact (sản phẩm tài liệu) phải link tới nơi nó đến từ (upstream) và link tới nơi nó nuôi (downstream).*

- **Upstream (ngược dòng):** artifact này được dẫn xuất từ đâu? Một FR link ngược tới PRD đã sinh ra nó. Một test link ngược tới story và FR mà nó kiểm chứng.
- **Downstream (xuôi dòng):** artifact này nuôi cái gì? Một BRD link xuôi tới các PRD nó tạo ra. Một PRD link xuôi tới các FR/NFR.

Vì sao bắt buộc link cả hai chiều? Vì truy vết phải đi được **cả hai hướng**:

- Từ trên xuống: "Yêu cầu nghiệp vụ này (BRD) đã được kiểm chứng chưa?" → đi xuôi tới test.
- Từ dưới lên: "Tại sao có ca test này?" → đi ngược tới story → FR → PRD → BRD.

Nếu chỉ link một chiều, bạn mất một nửa khả năng điều tra. Trong template, mỗi file khai báo cả hai chiều ngay trong frontmatter, ví dụ user story:

```yaml
traceability:
  upstream:
    - EPIC-001-<slug>
    - FR-001-<slug>
  informed_by:
    - UX-001-<slug>
  downstream:
    - TEST-001-<slug>
```

Lưu ý có thêm `informed_by:` cho các tầng cắt ngang (UX, ADR) — phân biệt rõ "tôi được dẫn xuất từ" (upstream) với "tôi được thông tin bởi" (informed_by). Đây chính là cách kiến trúc tách dòng chảy tuyến tính khỏi ảnh hưởng cắt ngang.

Sơ đồ dưới đây tái hiện đúng chuỗi traceability của repo. Mũi tên liền (`-->`) là dòng chảy tuyến tính; mũi tên đứt (`-.->`) là ảnh hưởng cắt ngang:

```mermaid
flowchart LR
    BRD["BRD<br/>00-discovery"] --> PRD["PRD<br/>01-product"]
    PRD --> FR["Functional Req<br/>02-requirements"]
    PRD --> NFR["Non-Functional Req<br/>02-requirements"]
    FR --> EPIC["Epic<br/>04-delivery"]
    NFR --> EPIC
    EPIC --> STORY["User Story<br/>04-delivery"]
    STORY --> TEST["Test Plan / Case<br/>04-delivery"]

    DESIGN["Architecture + ADR<br/>03-design"] -.informs.-> EPIC
    DESIGN -.informs.-> STORY
    RESEARCH["Research<br/>00-discovery"] -.feeds.-> BRD
    UX["UX<br/>03-design"] -.informs.-> STORY
```

### Ma trận traceability

Tất cả các link rời rạc được tổng hợp vào một nơi duy nhất: thư mục `traceability/`, chứa **ma trận truy vết** (`TRACE-matrix.md`). Mỗi **hàng** của ma trận là một sợi chỉ xuyên suốt: một yêu cầu đi từ nhu cầu kinh doanh tới test. Đây là cấu trúc đúng theo template:

| BRD | PRD | FR | NFR | Epic | Story | Test |
|-----|-----|----|-----|------|-------|------|
| BRD-001-... | PRD-001-... | FR-001-... | NFR-001-... | EPIC-001-... | STORY-001-... | TEST-001-... |

Sức mạnh của ma trận là **phát hiện lỗ hổng tức thì**:

- Ô **Test** trống = một yêu cầu chưa được kiểm chứng (một gap).
- Một **Story** không có **FR** ở thượng nguồn = scope creep (phình phạm vi) — có người đang build thứ không ai yêu cầu.

Owner của ma trận là Business Analyst, duy trì cùng Product Manager và QA. Ma trận này *tiêu thụ* link chứ không nuôi tầng nào tiếp theo — nó là điểm cuối, phục vụ audit và sign-off khi release.

---

## 5. Ví dụ xuyên suốt: NovaApp mini-app Payments

Hãy đi MỘT sợi chỉ hoàn chỉnh. **NovaApp** là một super-app hư cấu với các mini-app generic: Payments, Booking, Wallet, Rewards. Ta theo mini-app **Payments**, cụ thể là tính năng thanh toán bằng quét mã QR.

### Tầng 1 — BRD (Why): `BRD-001-novaapp-payments-qr.md`

> **Vấn đề kinh doanh:** Người dùng NovaApp Payments hiện chỉ thanh toán được bằng nhập số tài khoản thủ công, gây chậm và sai sót tại quầy. Đối thủ đã có quét QR. Việc thiếu QR làm giảm tỷ lệ hoàn tất thanh toán tại điểm bán.
>
> **Mục tiêu:** Tăng tỷ lệ hoàn tất thanh toán tại quầy từ 82% lên 92%.
> **Owner:** Business Analyst.

BRD nói bằng ngôn ngữ nghiệp vụ — *không* nhắc tới công nghệ. Nó link **downstream** tới PRD.

### Tầng 2 — PRD (What): `PRD-001-novaapp-payments-qr.md`

> **Tổng quan sản phẩm:** Bổ sung luồng "Quét QR để trả" trong mini-app Payments. Người dùng mở camera, quét mã QR của người bán, xác nhận số tiền, hoàn tất.
>
> **Persona:** Người dùng Payments đã xác minh danh tính.
> **Non-goals:** Không hỗ trợ QR liên ngân hàng quốc tế ở phiên bản này.
> **Owner:** Product Manager.

PRD link **upstream** tới `BRD-001` và **downstream** tới các FR/NFR. Đây là nơi "vấn đề kinh doanh" biến thành "hình hài sản phẩm".

### Tầng 3a — FR (Exactly-what): `FR-001-novaapp-payments-qr-scan.md`

> **Mô tả:** Hệ thống phải cho phép người dùng Payments đã xác minh quét mã QR của người bán và khởi tạo giao dịch thanh toán.
>
> **Actor:** Người dùng Payments đã xác minh.
> **Preconditions:** Ứng dụng được cấp quyền camera; người dùng có số dư khả dụng.
> **Acceptance criteria:** *Given* người dùng đã xác minh có quyền camera, *when* họ quét một mã QR người bán hợp lệ, *then* màn hình xác nhận hiển thị tên người bán và ô nhập số tiền.
> **Priority:** must. **Owner:** Business Analyst.

FR là **atomic** (nguyên tử) và **testable** (kiểm chứng được). Nó link upstream tới `PRD-001`, downstream tới story và test.

### Tầng 3b — NFR (How-well): `NFR-001-novaapp-payments-qr-latency.md`

> **Category:** Performance.
> **Metric:** p95 latency của API xác nhận thanh toán QR.
> **Target:** p95 ≤ 700 ms dưới 800 giao dịch đồng thời.
> **Rationale:** Thanh toán tại quầy nằm trên đường tới hạn (critical path); xác nhận chậm khiến người dùng và người bán bỏ dở giao dịch.
> **Owner:** Tech Lead / Architect.

NFR ghép một **metric đo được** với một **target cụ thể** và một **lý do**. "Phải nhanh" là vô nghĩa; "p95 ≤ 700 ms dưới 800 giao dịch đồng thời" thì kiểm chứng được.

### Tầng 4 — Epic: `EPIC-001-novaapp-payments-qr.md`

> **Summary:** Toàn bộ năng lực "Quét QR để trả" cho mini-app Payments.
> **Goal:** Đạt mục tiêu BRD về tỷ lệ hoàn tất tại quầy.
> **Child stories:** STORY-001 (quét QR), STORY-002 (xác nhận số tiền), STORY-003 (biên nhận).
> **Owner:** Product Manager / Delivery Lead.

Epic *nhóm* các story liên quan dưới một kết quả chung. Nó link upstream tới PRD + FR/NFR, và được Design (architecture + ADR) *thông tin cho*.

### Tầng 5 — User Story (Build): `STORY-001-novaapp-payments-scan-qr.md`

> **As a** người dùng Payments đã xác minh, **I want** quét mã QR của người bán bằng camera trong app, **so that** tôi thanh toán nhanh tại quầy mà không phải nhập số tài khoản thủ công.
>
> **Acceptance criteria (Given/When/Then):**
> 1. *Given* app có quyền camera, *when* người dùng mở "Quét QR để trả", *then* khung camera hiện ra và nhận diện mã QR.
> 2. *Given* một mã QR người bán hợp lệ, *when* quét xong, *then* màn hình xác nhận hiển thị tên người bán.
> 3. *Given* một mã QR không hợp lệ, *when* quét, *then* hiện thông báo lỗi và mời quét lại.
>
> **Owner:** Product Manager / Delivery Lead (viết cùng team).

Story là **đơn vị bàn giao** — đủ nhỏ để build trong một vòng lặp, đủ giá trị để demo. Frontmatter của nó khai báo upstream `EPIC-001` + `FR-001`, informed_by `UX-001`, downstream `TEST-001`.

### Tầng 6 — Test: `TEST-001-novaapp-payments-qr.md`

> **Scope:** Kiểm chứng happy path quét-và-trả bằng QR và các ca lỗi chính, đối chiếu `FR-001` và `NFR-001`.

| Case ID | Mô tả | Verifies | Kết quả |
|---------|-------|----------|---------|
| TC-01 | Quét QR người bán hợp lệ → màn xác nhận | FR-001 / STORY-001 | (pass/fail) |
| TC-02 | Quét QR không hợp lệ → báo lỗi | FR-001 | (pass/fail) |
| TC-03 | Độ trễ xác nhận dưới tải | NFR-001 | (pass/fail) |

> **Owner:** QA.

Test **khép kín vòng truy vết**: từ nhu cầu kinh doanh (BRD-001) tới bằng chứng hành vi (TC-01 pass). Khi cả ba ca pass, sợi chỉ này hoàn chỉnh.

### Sợi chỉ này trên ma trận

Một hàng duy nhất trong `traceability/TRACE-matrix.md` ghi lại toàn bộ:

| BRD | PRD | FR | NFR | Epic | Story | Test |
|-----|-----|----|-----|------|-------|------|
| BRD-001-novaapp-payments-qr | PRD-001-novaapp-payments-qr | FR-001-payments-qr-scan | NFR-001-payments-qr-latency | EPIC-001-payments-qr | STORY-001-scan-qr | TEST-001-payments-qr |

Nhìn một hàng, bạn biết ngay tính năng QR của Payments đã có đầy đủ chuỗi — không ô nào trống, nghĩa là không gap.

---

## 6. Áp dụng cho super-app: nhiều đội, một kiến trúc

NovaApp không chỉ có Payments. Nó có shell (vỏ ứng dụng chứa các mini-app), nhiều mini-app (Payments, Booking, Wallet, Rewards), và một nền tảng dùng chung (đăng nhập, ví danh tính, thông báo). Mỗi phần do một đội khác nhau làm. Kiến trúc `product-docs/` mở rộng tự nhiên theo ba lớp:

- **Shell docs.** Tài liệu cho chính vỏ super-app: cách điều hướng giữa các mini-app, vòng đời mini-app, khung điều hướng chung. Đây là một bộ `product-docs/` riêng cho đội shell.

- **Per-mini-app docs.** Mỗi mini-app có một bộ `product-docs/` của riêng nó. Đội Payments chạy chuỗi BRD→Test cho QR; đội Rewards chạy chuỗi của họ cho bậc thưởng (rewards tier). Hai đội dùng **cùng kiến trúc, cùng quy ước đặt tên, cùng cách traceability** — nên một người chuyển đội vẫn đọc hiểu ngay.

- **Shared platform docs.** Các năng lực dùng chung (đăng nhập một lần, ví danh tính, hạ tầng thông báo) có bộ tài liệu riêng. Mini-app *tham chiếu* (reference) tới yêu cầu nền tảng bằng link traceability thay vì sao chép — ví dụ một FR của Payments có thể khai báo `informed_by: NFR-PLATFORM-003-auth-latency`.

Lợi ích lớn nhất ở quy mô super-app: **kiến trúc lặp lại đồng nhất.** Vì mọi đội dùng `00-discovery → 04-delivery` với cùng quy ước, lãnh đạo sản phẩm có thể tổng hợp ma trận traceability của tất cả mini-app. Họ xem được **bức tranh phủ sóng toàn ecosystem** — yêu cầu nào chưa có test, story nào không có yêu cầu — bất kể đội nào viết. Một kiến trúc, nhiều đội, một ngôn ngữ chung.

---

## 🛠 Bài tập thực hành

Mục tiêu: tự tay đi MỘT sợi chỉ traceability hoàn chỉnh.

1. **Copy kiến trúc.** Sao chép toàn bộ thư mục `templates/product-docs/` vào một thư mục làm việc của bạn (ví dụ `docs/product-docs/` trong một repo tập). Mở vài file `README.md` để làm quen vai trò từng thư mục.

2. **Chọn một tính năng nhỏ.** Dùng một mini-app NovaApp (gợi ý: tính năng "đặt lịch" của Booking, hoặc "nạp ví" của Wallet). *Nếu bạn muốn dùng một mini-app thật của tổ chức mình, hãy làm nội bộ — đừng đưa vào giáo trình mở này.*

3. **Điền MỘT chuỗi đầy đủ**, mỗi file copy từ `_TEMPLATE-*.md` tương ứng và đổi tên đúng quy ước:
   - `00-discovery/brd/BRD-001-<slug>.md` — nêu vấn đề nghiệp vụ + mục tiêu đo được.
   - `01-product/prd/PRD-001-<slug>.md` — khung sản phẩm, link upstream BRD-001.
   - `02-requirements/functional/FR-001-<slug>.md` — một hành vi atomic, có acceptance criteria.
   - `02-requirements/non-functional/NFR-001-<slug>.md` — một thuộc tính chất lượng *đo được* (ví dụ: độ trễ, uptime). Điền `metric:`, `target:`, `rationale:`. *(Nếu tính năng của bạn không có ràng buộc chất lượng rõ ràng, ghi chú "không áp dụng" và để cột NFR trống — nhưng hãy chủ động kiểm tra, đừng bỏ quên.)*
   - `04-delivery/stories/STORY-001-<slug>.md` — câu "As a / I want / so that" + Given/When/Then.
   - `04-delivery/test-plans/TEST-001-<slug>.md` — ít nhất ba ca test, cột "Verifies" trỏ về FR-001.

4. **Khai báo traceability đúng hai chiều.** Trong frontmatter mỗi file, điền khối `traceability:` với `upstream` và `downstream`. Kiểm tra: từ TEST-001 bạn có lần ngược được tới BRD-001 không?

5. **Cập nhật ma trận.** Thêm một hàng vào `traceability/TRACE-matrix.md` ghi lại sợi chỉ vừa tạo. Tự hỏi: có ô nào trống không? Nếu có, đó là một gap — ghi chú dưới mục "Coverage notes / gaps".

> **Tiêu chí hoàn thành:** Một người khác mở ma trận của bạn, chọn một hàng, và lần được từ test ngược về nhu cầu kinh doanh chỉ bằng cách bấm theo các link — không cần hỏi bạn câu nào.

<!-- -->

> 👉 **Tham khảo đáp án:** [`examples/nova-superapp/docs/product-docs/`](../../../examples/nova-superapp/docs/product-docs/) có nguyên một chuỗi BRD-001 → TEST-001 đã điền + [`TRACE-matrix.md`](../../../examples/nova-superapp/docs/product-docs/traceability/TRACE-matrix.md). Làm xong bài tập rồi mở ra đối chiếu.

---

## Tóm tắt

- Tài liệu Markdown rời rạc không đủ; một **kiến trúc tài liệu** mang lại truy vết nguồn gốc, không sót yêu cầu, và onboard nhanh.
- Chuỗi cốt lõi là **BRD → PRD → FR/NFR → Epic → User Story → Test**, ánh xạ tới **Why → What → exactly-what → how-well → build → verify**.
- Thư mục `templates/product-docs/` đánh số `00 → 04` để mã hoá dòng SDLC; mỗi thư mục có `README.md` tự mô tả vai trò, đặt tên, traceability, template và owner.
- **Traceability** đòi hỏi mỗi artifact link cả **upstream** (nguồn gốc) lẫn **downstream** (cái nó nuôi); tầng Design/ADR và UX *thông tin cho* delivery thay vì nằm trên đường thẳng.
- **Ma trận truy vết** trong `traceability/` tổng hợp mọi link; ô trống = gap nhìn thấy được.
- Ở quy mô **super-app**, cùng một kiến trúc lặp lại cho shell, từng mini-app, và nền tảng dùng chung — cho phép tổng hợp độ phủ toàn ecosystem.

---

## Đọc tiếp

- **Lesson 3B — Contract: Hợp đồng API giữa các đội:** chuỗi BRD→Test ở trên sống *bên trong* một mini-app. Khi một yêu cầu chạm **ranh giới giữa các đội**, nó đi qua một **contract**. Lesson 3B dạy bạn viết contract, đặt nó vào thư mục/repo nào, và versioning khi nó đổi.
- **Lesson 4 — Git & Pull Request:** Khi đã có kiến trúc tài liệu, bước tiếp theo là quản lý thay đổi tài liệu *như code* — qua nhánh, commit, và pull request để review. Lesson 4 sẽ chỉ cách đưa chuỗi BRD→Test của bạn qua một quy trình PR.
- **Tham chiếu kiến trúc:** Mở `templates/product-docs/traceability/` và đọc `README.md` + `_TEMPLATE-traceability-matrix.md` để nắm vững cách duy trì ma trận khi dự án lớn lên.
