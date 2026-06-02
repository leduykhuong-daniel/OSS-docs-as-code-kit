---
title: "Lesson 1 — Tại sao Documentation-as-Code"
track: fundamentals
lesson: 1
status: draft
date: "2026-06-02"
est_pages: 6
language: vi
---

# Lesson 1 — Tại sao Documentation-as-Code

> Hiểu vì sao tài liệu nên được đối xử như mã nguồn, và cách tư duy này cứu đội của bạn khỏi những tài liệu lỗi thời gây ra lỗi thật.

## Mục tiêu học tập

Sau lesson này, người học sẽ:

- Giải thích được hiện tượng "tài liệu mục nát" (documentation rot — tài liệu cũ dần và lệch khỏi thực tế) và vì sao nó nguy hiểm.
- Nắm 4 thói quen cốt lõi của Documentation-as-Code (tài liệu viết và quản lý như mã nguồn): plain text, version control, review qua pull request, và CI/CD tự kiểm tra.
- Hiểu vì sao tài liệu lỗi thời còn tệ hơn nhiều trong bối cảnh super-app (siêu ứng dụng) và mini-app (ứng dụng nhỏ chạy bên trong super-app).
- Nhận diện 3 anti-pattern (mẫu sai phổ biến) hay gặp khi viết tài liệu.
- Tự liệt kê và phân loại tài liệu của đội mình theo nguy cơ mục nát.

---

## 1. Vấn đề: tài liệu truyền thống mục nát

Hãy bắt đầu bằng một câu chuyện có thật về mặt mô típ, dù nhân vật là hư cấu.

NovaApp là một super-app (siêu ứng dụng) — một ứng dụng lớn chứa nhiều mini-app bên trong: Payments (thanh toán), Booking (đặt chỗ), Wallet (ví), và Rewards (điểm thưởng). Mỗi mini-app do một đội riêng phụ trách. Tất cả chạy chung trên một "shell" (lớp vỏ ứng dụng dùng chung).

Đội Payments có một tài liệu mô tả API hoàn tiền (refund). Tài liệu này được viết trong một file Word, lưu trên ổ đĩa chia sẻ, rồi dán một bản nữa lên Confluence (công cụ wiki nội bộ) cho "dễ tra cứu". Sáu tháng trước, tài liệu ghi rõ:

> Trường `amount` tính bằng đơn vị đồng (VND), số nguyên.

Rồi một ngày, đội Payments đổi đơn vị sang "đồng nhân 100" (lưu theo xu, giống cách Stripe lưu cent) để tránh lỗi làm tròn. Họ sửa code, sửa test, ship lên production. Nhưng tài liệu Word kia thì... không ai nhớ tới. Nó nằm im trong ổ đĩa, vẫn ghi "đơn vị đồng".

Ba tuần sau, đội Booking cần tích hợp hoàn tiền khi khách hủy đặt chỗ. Một lập trình viên mới mở tài liệu Word, đọc "đơn vị đồng", và viết code truyền số `50000` để hoàn 50.000 đồng. Hệ thống hiểu đó là 50.000 xu — tức 500 đồng. Khách bị hoàn thiếu tiền. Bug lọt ra production, gây khiếu nại, và mất nửa ngày để truy ngược nguyên nhân.

Đây chính là **tài liệu mục nát** (documentation rot).

| Triệu chứng | Mô tả |
|---|---|
| Sống biệt lập | Tài liệu nằm trong Word / Confluence, tách rời khỏi nơi code thật sự sống. |
| Lệch pha với code | Code đổi nhưng tài liệu không đổi theo — không có cơ chế nào buộc chúng đi cùng nhau. |
| Không ai sở hữu | "Tài liệu là việc của người khác" — nên cuối cùng không ai cập nhật. |
| Khó phát hiện sai | Không có công cụ nào báo "tài liệu này đã cũ". Người đọc tin nó cho đến khi dính lỗi. |

> 💡 **Analogy:** Tài liệu tách rời khỏi code giống như tấm bản đồ giấy của một thành phố đang xây dựng liên tục. Bản đồ in ra hôm nay, ngày mai đã có con đường mới mà bản đồ không biết. Bạn càng tin bản đồ cũ, bạn càng dễ đi lạc.

Vấn đề gốc rễ không phải là "người ta lười cập nhật". Vấn đề là **quy trình** không buộc tài liệu phải sống chung một vòng đời với code. Khi cập nhật tài liệu là một việc tùy hứng, tách biệt, nó sẽ luôn bị bỏ lại phía sau.

---

## 2. Nguyên lý cốt lõi: coi tài liệu như mã nguồn

Documentation-as-Code đảo ngược tình thế bằng một ý tưởng đơn giản: **hãy đối xử với tài liệu y như cách bạn đối xử với mã nguồn.** Mọi công cụ, thói quen, và kỷ luật mà đội kỹ sư đã dùng cho code suốt nhiều năm — giờ áp dụng luôn cho tài liệu.

Cụ thể, có 4 thói quen cốt lõi:

**1. Plain text (văn bản thuần) — viết bằng Markdown.**
Tài liệu được viết bằng Markdown (ngôn ngữ đánh dấu văn bản đơn giản, dùng ký hiệu như `#` cho tiêu đề, `-` cho danh sách). File Markdown là text thuần, đọc được bằng bất kỳ trình soạn thảo nào, và quan trọng nhất: công cụ quản lý phiên bản có thể so sánh từng dòng. Không còn file `.docx` nhị phân mà bạn không thể biết "ai đã đổi gì".

**2. Version control (quản lý phiên bản) — dùng Git.**
Tài liệu sống trong Git (hệ thống quản lý phiên bản phổ biến nhất), cùng repository (kho mã) với code mà nó mô tả. Mỗi thay đổi tài liệu là một commit (một lần ghi nhận thay đổi vào lịch sử Git). Bạn có lịch sử đầy đủ: ai sửa, sửa gì, khi nào, vì sao.

**3. Review qua pull request.**
Mọi thay đổi tài liệu đi qua pull request / PR (yêu cầu gộp thay đổi — cơ chế để đồng đội xem xét và duyệt trước khi gộp vào nhánh chính). Tài liệu được "soi" như code: đồng nghiệp đọc, góp ý, đề nghị sửa, rồi mới duyệt. Chất lượng tài liệu được kiểm soát ngay tại cửa ngõ.

**4. CI/CD tự kiểm tra.**
CI (Continuous Integration — tích hợp liên tục, hệ thống tự chạy kiểm tra mỗi khi có thay đổi) tự động kiểm tra tài liệu: link gãy không? định dạng đúng chuẩn không? thuật ngữ có nhất quán không? Nếu tài liệu sai, CI báo đỏ và chặn lại — y như khi test code thất bại.

> 💡 **Analogy:** Nếu code là "phần mềm chạy được", thì tài liệu là "phần mềm cho con người chạy". Cả hai đều cần được kiểm thử, review, và bảo trì. Documentation-as-Code chỉ đơn giản là thừa nhận điều đó và áp dụng cùng một bộ kỷ luật.

Điểm mấu chốt: 4 thói quen này không phải 4 việc rời rạc. Chúng tạo thành một **vòng khép kín** buộc tài liệu phải đi cùng code. Bạn không thể quên cập nhật tài liệu, vì nó nằm ngay trong PR sửa code, và CI sẽ nhắc bạn.

---

## 3. Vì sao điều này quan trọng

Khi tài liệu sống như code, ba điều giá trị xuất hiện.

**Tài liệu đồng bộ với code — vì đi cùng một PR.**
Đây là lợi ích lớn nhất. Khi đội Payments đổi đơn vị `amount`, họ sửa code và sửa tài liệu **trong cùng một pull request**. Người review thấy cả hai cùng lúc. Nếu lập trình viên quên sửa tài liệu, người review sẽ hỏi: "Code đổi đơn vị rồi, tài liệu đâu?" Tài liệu lỗi thời không còn cơ hội tồn tại âm thầm.

**Rào cản đóng góp thấp.**
Ai cũng có thể sửa tài liệu: chỉ cần sửa một file text và mở PR. Không cần xin quyền vào Confluence, không cần "liên hệ người quản lý trang". Một lập trình viên thấy tài liệu sai có thể vá ngay tại chỗ trong 2 phút. Tài liệu trở thành tài sản chung mà cả đội cùng chăm sóc.

**Tài liệu là sản phẩm bàn giao hạng nhất.**
Khi tài liệu đi qua review và CI giống như code, nó được nâng lên vị thế "sản phẩm bàn giao hạng nhất" (first-class deliverable) — ngang hàng với code, chứ không phải việc phụ làm cho có. Định nghĩa "xong" (definition of done) của một tính năng bao gồm cả tài liệu.

### Vì sao điều này TỆ HƠN trong bối cảnh super-app/mini-app

Trong một ứng dụng đơn lẻ, tài liệu mục nát đã gây phiền. Nhưng với kiến trúc super-app, hậu quả nhân lên nhiều lần. Đây là kiến thức ngành công khai — Payments, Booking, Wallet, Rewards của NovaApp minh họa rõ:

| Đặc điểm super-app | Vì sao làm tài liệu mục nát nguy hiểm hơn |
|---|---|
| **Nhiều đội độc lập** | Booking đọc tài liệu của Payments. Tài liệu sai của một đội gây lỗi cho đội khác — lỗi vượt ranh giới đội. |
| **Shell dùng chung** | Mọi mini-app phụ thuộc vào hợp đồng (contract) của shell. Tài liệu shell lỗi thời làm sai lệch toàn bộ các mini-app cùng lúc. |
| **Mini-app vòng đời độc lập** | Wallet ship hằng tuần, Rewards ship hằng tháng. Khi vòng đời lệch nhau, tài liệu là "ngôn ngữ chung" duy nhất giữ mọi người đồng bộ — nếu nó sai, không còn điểm tựa nào. |

Trong super-app, tài liệu không chỉ là "ghi chú cho chính mình". Nó là **hợp đồng giao tiếp giữa các đội**. Một hợp đồng sai sẽ phá vỡ niềm tin và gây lỗi dây chuyền. Đây chính là lúc Documentation-as-Code chuyển từ "tốt nếu có" sang "bắt buộc phải có".

---

## 4. Bộ công cụ tối thiểu

Tin tốt: bạn không cần công cụ đắt tiền hay phức tạp. Bộ tối thiểu chỉ gồm 4 thành phần, và đa số đội kỹ sư đã có sẵn ba trong số đó.

| Thành phần | Vai trò | Lesson đào sâu |
|---|---|---|
| **Markdown** | Định dạng viết tài liệu — text thuần, dễ đọc, dễ so sánh | Lesson 2 |
| **Git** | Quản lý phiên bản — lịch sử, nhánh, lịch sử thay đổi | Lesson sau |
| **Pull request** | Cơ chế review — đồng đội duyệt trước khi gộp | Lesson sau |
| **CI** | Tự động kiểm tra — link, định dạng, nhất quán | Lesson sau |

Ở lesson này, bạn chỉ cần nắm **bức tranh tổng quan**: 4 mảnh ghép này phối hợp ra sao. Chúng ta chưa đào sâu vào cú pháp Markdown hay cấu hình CI — các lesson sau sẽ làm việc đó từng bước.

> 📌 **Lưu ý:** Đừng để "bộ công cụ" làm bạn nản. Bản chất Documentation-as-Code là **thói quen**, không phải công cụ. Một đội dùng Markdown + Git + PR cơ bản đã đạt 80% giá trị. Công cụ tinh vi hơn chỉ là tối ưu phần còn lại.

---

## 5. Chuyển đổi tư duy và các anti-pattern

Áp dụng Documentation-as-Code đòi hỏi một bước **chuyển đổi tư duy** (mindset shift). Công cụ là phần dễ; thay đổi thói quen mới là phần khó. Dưới đây là 3 anti-pattern (mẫu sai phổ biến) bạn cần nhận diện và tránh.

**Anti-pattern 1 — Over-documentation (tài liệu hóa quá mức).**
Viết quá nhiều, quá chi tiết, ghi lại cả những thứ hiển nhiên từ code. Hệ quả: tài liệu phình to, không ai đọc hết, và càng nhiều chữ thì càng nhiều thứ bị mục nát. Nguyên tắc: chỉ viết những gì code **không tự nói ra** — như lý do thiết kế (vì sao đổi đơn vị `amount`), hợp đồng giữa các đội, và bối cảnh quyết định.

**Anti-pattern 2 — Docs-as-afterthought (tài liệu là việc làm sau cùng).**
Code xong, ship xong, rồi mới "khi nào rảnh sẽ viết tài liệu". Mà "khi nào rảnh" thì không bao giờ đến. Hệ quả: tài liệu luôn trễ và luôn thiếu. Cách sửa: đưa tài liệu vào **cùng PR với code**, và coi nó là một phần của định nghĩa "xong".

**Anti-pattern 3 — "Tài liệu là việc của người khác".**
Lập trình viên nghĩ đó là việc của technical writer; technical writer thì không hiểu sâu code. Quả bóng trách nhiệm bị đá qua đá lại. Hệ quả: không ai thật sự sở hữu tài liệu. Cách sửa: người **gần code nhất** sở hữu tài liệu của phần đó. Documentation-as-Code làm việc này khả thi vì sửa tài liệu giờ chỉ là sửa một file text và mở PR.

| Anti-pattern | Dấu hiệu nhận biết | Hướng sửa |
|---|---|---|
| Over-documentation | Tài liệu dài, lặp lại code, không ai đọc | Chỉ ghi cái code không nói được |
| Docs-as-afterthought | Tài liệu luôn trễ hơn code | Tài liệu vào cùng PR với code |
| "Việc của người khác" | Không ai chịu trách nhiệm | Người gần code nhất sở hữu |

> 💡 Tư duy mới gói gọn trong một câu: **"Tài liệu chưa cập nhật thì tính năng chưa xong."** Khi cả đội tin điều này, tài liệu mục nát gần như biến mất.

---

## 6. Repo này là một ví dụ sống

Điều thú vị: chính bộ kit (bộ công cụ dạy học) mà bạn đang đọc đây cũng được tổ chức theo nguyên lý Documentation-as-Code. Nó không chỉ *nói* về Docs-as-Code — nó *là* một ví dụ Docs-as-Code đang chạy.

Hãy nhìn cách repo này sắp xếp, để bạn có một mô hình mẫu để tham khảo:

| Đường đi trong repo | Vai trò |
|---|---|
| `docs/lessons/` | Các bài học (như chính file này) — viết bằng Markdown, có frontmatter (khối metadata ở đầu file giữa hai dòng `---`), sống trong Git. |
| `templates/product-docs/` | Bộ mẫu tài liệu sản phẩm theo vòng đời: `00-discovery/` (BRD), `01-product/` (PRD, product brief, roadmap), `02-requirements/`, `03-design/`, `04-delivery/`. |
| `skills/docs-as-code-intro/` | Skill (kỹ năng đóng gói cho trợ lý AI) giới thiệu Docs-as-Code — minh họa cách đóng gói tri thức thành đơn vị tái dùng được. |

Mọi file trong các thư mục này đều là Markdown, đi qua Git, được review qua pull request, và kiểm tra bởi CI (xem thư mục `.github/workflows/`). Khi bạn học xong khóa này và muốn áp dụng, bạn có thể **sao chép thẳng** bộ mẫu trong `templates/product-docs/` để khởi động tài liệu cho dự án của mình.

> 📌 Mở thử file `templates/product-docs/00-discovery/brd/_TEMPLATE-brd.md` để thấy một mẫu BRD (Business Requirements Document — tài liệu yêu cầu nghiệp vụ) thực tế trông như thế nào. Đây là minh chứng sống cho mọi điều lesson này vừa trình bày.

---

## 🛠 Bài tập thực hành

Mục tiêu: tập "nhìn" tài liệu qua lăng kính nguy cơ mục nát.

**Bước 1 — Liệt kê.**
Lập một danh sách các tài liệu hiện có của đội bạn. Nếu bạn chưa có đội thật, hãy tưởng tượng bạn phụ trách mini-app **Booking** của NovaApp và liệt kê các tài liệu giả định (ví dụ: tài liệu API đặt chỗ, hướng dẫn tích hợp hoàn tiền với Payments, mô tả luồng hủy chỗ, ghi chú cấu hình shell).

**Bước 2 — Phân loại nguy cơ mục nát.**
Với mỗi tài liệu, gán một mức **Cao / Trung / Thấp** kèm lý do ngắn. Gợi ý tiêu chí:

- Tài liệu mô tả thứ **thay đổi thường xuyên** (API, hợp đồng giữa các đội) → nguy cơ **Cao**.
- Tài liệu sống **tách rời code** (Word, Confluence, ổ đĩa chia sẻ) → nguy cơ tăng.
- Tài liệu **không ai sở hữu rõ ràng** → nguy cơ tăng.
- Tài liệu mô tả thứ **ổn định, ít đổi** (nguyên tắc thiết kế nền tảng) và **sống cạnh code** → nguy cơ **Thấp**.

**Bước 3 — Trình bày.**
Lập một bảng nhỏ như sau:

| Tài liệu | Nơi lưu hiện tại | Nguy cơ mục nát | Lý do |
|---|---|---|---|
| API hoàn tiền Booking | Confluence | Cao | Đổi thường xuyên, tách rời code |
| ... | ... | ... | ... |

**Bước 4 — Suy ngẫm.**
Chọn một tài liệu nguy cơ Cao và viết 2-3 câu: nếu chuyển nó sang Documentation-as-Code (Markdown + Git + PR + CI), nguy cơ sẽ giảm như thế nào?

---

## Tóm tắt (Key takeaways)

- **Tài liệu truyền thống mục nát** vì sống biệt lập (Word, Confluence) và không bị buộc đồng bộ với code. Câu chuyện NovaApp Payments đổi đơn vị `amount` cho thấy tài liệu lỗi thời gây lỗi thật.
- **Documentation-as-Code** coi tài liệu như mã nguồn, qua 4 thói quen: **plain text (Markdown)**, **version control (Git)**, **review qua pull request**, và **CI/CD tự kiểm tra**.
- **Lợi ích lớn nhất:** tài liệu và code đi cùng một PR → luôn đồng bộ. Cộng thêm: rào cản đóng góp thấp và tài liệu thành sản phẩm bàn giao hạng nhất.
- **Trong super-app/mini-app, mọi thứ tệ hơn:** nhiều đội độc lập, shell dùng chung, vòng đời lệch nhau khiến tài liệu thành hợp đồng giao tiếp sống còn giữa các đội.
- **Bộ công cụ tối thiểu** chỉ gồm Markdown + Git + PR + CI — đa số đội đã có sẵn.
- **Tránh 3 anti-pattern:** over-documentation, docs-as-afterthought, "việc của người khác". Kim chỉ nam: *"Tài liệu chưa cập nhật thì tính năng chưa xong."*
- **Repo này là ví dụ sống:** xem `docs/lessons/`, `templates/product-docs/`, và `skills/docs-as-code-intro/`.

---

## Đọc tiếp

- **Lesson 2 — Viết bằng Markdown:** đào sâu cú pháp Markdown — tiêu đề, danh sách, bảng, link, callout — để bạn viết tài liệu sạch và nhất quán.
- **Tham khảo bộ mẫu:** `templates/product-docs/` — sao chép để khởi động tài liệu BRD/PRD/requirements/design/delivery cho dự án của bạn.
- **Tham khảo skill:** `skills/docs-as-code-intro/SKILL.md` — bản tóm tắt đóng gói các nguyên lý của lesson này dưới dạng skill tái dùng được.
