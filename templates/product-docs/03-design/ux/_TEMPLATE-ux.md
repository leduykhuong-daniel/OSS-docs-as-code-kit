---
id: UX-001
title: <Tên luồng UX ngắn gọn>
status: draft            # draft | in-review | approved | implemented | deprecated
owner: <UX Designer / Nhà thiết kế trải nghiệm người dùng>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
language: vi
traceability:
  upstream:
    - PRD-001-<slug>
    - FR-001-<slug>           # yêu cầu chức năng mà luồng UX này hiện thực
  downstream:
    - STORY-001-<slug>        # User Story sử dụng đặc tả UX này làm căn cứ thiết kế
---

# UX-001: <Tên luồng UX ngắn gọn>

## 1. Tóm tắt (Overview)

> Mô tả 2–3 câu về luồng UX này: người dùng làm gì, kết quả họ đạt được, và lý do luồng này quan trọng.

_Ví dụ (NovaApp):_ Luồng này cho phép người dùng đã xác minh nạp tiền vào ví NovaApp từ tài khoản ngân hàng đã liên kết — không cần rời khỏi ứng dụng — với tối đa bốn bước thao tác.

---

## 2. Persona người dùng (User Persona)

> Ai là người thực hiện luồng này? Nhu cầu và kỳ vọng chính của họ là gì?

| Trường | Nội dung |
|--------|----------|
| **Tên persona** | <Ví dụ: Người dùng thông thường — Minh> |
| **Mô tả ngắn** | <Tuổi, nghề nghiệp, mức độ am hiểu kỹ thuật> |
| **Mục tiêu** | <Điều họ muốn đạt được trong luồng này> |
| **Nỗi lo (Pain points)** | <Điều họ lo ngại hoặc ngại làm> |

---

## 3. Điều kiện trước (Preconditions)

> Những điều kiện nào phải đúng trước khi người dùng bắt đầu luồng này?

- <Ví dụ: Người dùng đã đăng nhập và hoàn thành xác minh danh tính.>
- <Ví dụ: Người dùng đã liên kết ít nhất một tài khoản ngân hàng.>

---

## 4. Luồng người dùng chính (Main User Flow)

> Từng bước người dùng thực hiện trong kịch bản (scenario) thành công (happy path).

| Bước | Màn hình / Trạng thái | Hành động của người dùng | Phản hồi của hệ thống |
|------|-----------------------|--------------------------|-----------------------|
| 1 | <Tên màn hình, ví dụ: Trang chủ Ví> | <Ví dụ: Nhấn nút "Nạp tiền"> | <Ví dụ: Điều hướng đến màn hình chọn ngân hàng> |
| 2 | <Tên màn hình> | <Hành động> | <Phản hồi> |
| 3 | <Tên màn hình> | <Hành động> | <Phản hồi> |
| 4 | <Màn hình xác nhận> | <Ví dụ: Nhấn "Xác nhận"> | <Ví dụ: Hiển thị thông báo thành công + cập nhật số dư> |

Sơ đồ luồng (tùy chọn — thay thế hoặc bổ sung bảng trên):

```mermaid
flowchart TD
    A["Màn hình khởi đầu"] --> B["<Bước 1>"]
    B --> C["<Bước 2>"]
    C --> D{"<Điểm quyết định>"}
    D -- "Thành công" --> E["<Màn hình thành công>"]
    D -- "Lỗi" --> F["<Màn hình lỗi / Xử lý lại>"]
```

---

## 5. Wireframe và đặc tả màn hình (Wireframes & Screen Specs)

> Mô tả từng màn hình chính. Đính kèm ảnh, liên kết Figma, hoặc sơ đồ ASCII nếu có.

### Màn hình 1 — <Tên màn hình>

- **Mục đích:** <Người dùng nhìn thấy gì, cần làm gì>
- **Thành phần chính (UI components):** <Danh sách nút, biểu mẫu, thông báo, …>
- **Liên kết thiết kế:** [Xem trên Figma](<URL Figma>) _(hoặc xem file `wireframes/<tên-file>`)_

### Màn hình 2 — <Tên màn hình>

- **Mục đích:** <…>
- **Thành phần chính:** <…>
- **Liên kết thiết kế:** <…>

_Thêm mục "Màn hình N" cho mỗi màn hình quan trọng của luồng._

---

## 6. Trạng thái đặc biệt (Edge States)

> Hệ thống hiển thị gì khi xảy ra các tình huống ngoài happy path?

| Trạng thái | Nguyên nhân | Giao diện / Phản hồi |
|------------|-------------|----------------------|
| Đang tải (Loading) | <Ví dụ: Đang chờ xác nhận từ ngân hàng> | <Spinner + thông báo "Đang xử lý…"> |
| Rỗng (Empty state) | <Ví dụ: Chưa có tài khoản ngân hàng nào được liên kết> | <Hình minh hoạ + nút "Liên kết ngay"> |
| Lỗi (Error) | <Ví dụ: Hết thời gian chờ từ cổng ngân hàng> | <Thông báo lỗi thân thiện + nút "Thử lại"> |
| <Trạng thái khác> | <…> | <…> |

---

## 7. Tiêu chí chấp nhận UX (UX Acceptance Criteria)

> Những điều cần đúng để tài liệu UX này được xem là hoàn chỉnh và sẵn sàng cho giai đoạn triển khai.

- [ ] Tất cả màn hình trong happy path đã có wireframe hoặc liên kết Figma.
- [ ] Mọi trạng thái đặc biệt (loading / empty / error) đã được đặc tả.
- [ ] Không có bước nào trong luồng chính bỏ trống hành động của hệ thống.
- [ ] <Tiêu chí bổ sung theo dự án>

---

## 8. Ghi chú và câu hỏi còn mở (Notes & Open Questions)

- <Ghi chú thiết kế, ví dụ: Cân nhắc bổ sung xác thực sinh trắc học ở bước xác nhận.>
- **Câu hỏi còn mở:** <Ví dụ: Giới hạn số tiền nạp tối đa mỗi giao dịch là bao nhiêu?>
