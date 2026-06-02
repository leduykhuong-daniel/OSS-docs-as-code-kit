---
id: ROADMAP-<scope>
title: <Tên lộ trình, ví dụ: NovaApp Wallet — 2026>
status: draft            # draft | in-review | approved | superseded
owner: <Quản lý Sản phẩm / Product Manager>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
language: vi
traceability:
  upstream:
    - PRD-001-<slug>          # PRD định hình các mục trong lộ trình
    - BRD-001-<slug>          # mục tiêu kinh doanh cấp trên (nếu có)
  downstream:
    - EPIC-001-<slug>         # Epic được ưu tiên từ lộ trình này
---

# ROADMAP-<scope>: <Tên lộ trình>

## 1. Mục tiêu lộ trình (Roadmap Goals)

> Lộ trình này bao gồm khoảng thời gian nào, sản phẩm / tính năng nào, và kết quả kinh doanh kỳ vọng là gì?

_Ví dụ (NovaApp):_ Lộ trình này bao gồm 3 quý (Q2–Q4 2026) cho nhóm tính năng NovaApp Wallet — từ nạp ví cơ bản đến thanh toán hóa đơn tự động — nhằm đạt 500.000 giao dịch/tháng vào cuối năm.

---

## 2. Lộ trình theo giai đoạn: Now / Next / Later

> **Now (Hiện tại)** — Đang làm hoặc đang kế hoạch triển khai trong chu kỳ hiện tại.
> **Next (Tiếp theo)** — Mục tiêu cho chu kỳ kế tiếp, đã có PRD rõ ràng.
> **Later (Sau này)** — Định hướng dài hạn; PRD chưa hoàn thiện.

### 2a. Now — <Tên quý / Tên giai đoạn, ví dụ: Q2 2026>

| # | Tính năng / Epic | Ưu tiên | PRD / Epic tham chiếu | Nhóm phụ trách | Trạng thái |
|---|-------------------|---------|----------------------|----------------|-----------|
| 1 | <Ví dụ: Nạp ví từ ngân hàng liên kết> | Cao | PRD-001-<slug> | <Tên nhóm> | <in-progress / planned> |
| 2 | <Tính năng> | <Cao / Trung bình / Thấp> | PRD-00X-<slug> | <Nhóm> | <Trạng thái> |

### 2b. Next — <Tên quý / Tên giai đoạn, ví dụ: Q3 2026>

| # | Tính năng / Epic | Ưu tiên | PRD / Epic tham chiếu | Nhóm phụ trách | Trạng thái |
|---|-------------------|---------|----------------------|----------------|-----------|
| 1 | <Tính năng> | <…> | <…> | <…> | planned |
| 2 | <Tính năng> | <…> | <…> | <…> | planned |

### 2c. Later — <Định hướng dài hạn>

| # | Tính năng / Epic | Ghi chú / Điều kiện kích hoạt |
|---|-------------------|-------------------------------|
| 1 | <Tính năng> | <Ví dụ: Phụ thuộc vào kết quả thử nghiệm Q3> |
| 2 | <Tính năng> | <Ghi chú> |

---

## 3. Tiêu chí ưu tiên (Prioritization Criteria)

> Giải thích cách các mục được xếp thứ tự ưu tiên.

| Tiêu chí | Trọng số | Mô tả |
|----------|----------|-------|
| Tác động người dùng | <Cao / Trung bình / Thấp> | <Số lượng người dùng bị ảnh hưởng và mức độ cải thiện trải nghiệm> |
| Giá trị kinh doanh | <…> | <Đóng góp vào mục tiêu doanh thu / tăng trưởng> |
| Nỗ lực triển khai | <…> | <Ước lượng công sức của đội ngũ kỹ thuật> |
| Phụ thuộc kỹ thuật | <…> | <Các tính năng hoặc hạ tầng phải hoàn thiện trước> |

---

## 4. Phụ thuộc và rủi ro (Dependencies & Risks)

**Phụ thuộc (Dependencies)**
- <Ví dụ: Tính năng "Nạp ví" yêu cầu tích hợp cổng ngân hàng hoàn thành trước cuối Q2 2026.>
- <Phụ thuộc khác>

**Rủi ro (Risks)**
- <Ví dụ: Quy định thanh toán trực tuyến có thể thay đổi, ảnh hưởng đến lịch trình Q3.>
- <Rủi ro khác>

---

## 5. Chỉ số thành công (Success Metrics)

| Chỉ số | Giá trị hiện tại | Mục tiêu | Kỳ đánh giá |
|--------|-----------------|----------|-------------|
| <Ví dụ: Số giao dịch ví / tháng> | <x> | <y> | <Cuối Q4 2026> |
| <Chỉ số khác> | <…> | <…> | <…> |

---

## 6. Lịch sử thay đổi (Changelog)

| Ngày | Thay đổi | Người cập nhật |
|------|----------|----------------|
| <YYYY-MM-DD> | <Ví dụ: Thêm tính năng X vào cột Next> | <Tên / Vai trò> |
