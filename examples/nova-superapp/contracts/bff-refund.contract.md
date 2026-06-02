---
id: CONTRACT-bff-refund
title: "BFF Refund API"
version: 2.0.0
status: active            # draft | active | deprecated
provider: bff
consumers: [booking, wallet]
supersedes: 1.0.0
owner: "@team-super-app"
created: "2026-05-20"
updated: "2026-06-02"
traceability:
  upstream:
    - FR-001-refund-reason
    - BRD-001-refund-compliance
    - ADR-001-make-refund-reason-required
  consumed_by:
    - bff/docs/refund-api.md
    - mini-apps/booking/docs/refund-integration.md
---

# Contract — BFF Refund API (v2)

> ★ Đây là **single source of truth** *(nguồn chân lý duy nhất)* cho API hoàn tiền của NovaApp. Cả tài liệu provider ([`bff/docs/refund-api.md`](../bff/docs/refund-api.md)) và tài liệu consumer ([`booking/docs/refund-integration.md`](../mini-apps/booking/docs/refund-integration.md)) đều trỏ về file này. **Không bản nào được tự mô tả lại danh sách field** — để tránh lệch (drift).
>
> **Provider:** BFF (đội super-app). API dùng chung cho mọi mini-app — consumer không gọi thẳng vào mini-app thanh toán.

## Endpoint

`POST /refunds`

## Request — các trường

| Trường      | Kiểu   | Bắt buộc  | Ghi chú |
|-------------|--------|-----------|---------|
| `order_id`  | string | ✅ có      | Mã đơn cần hoàn tiền |
| `amount`    | number | ✅ có      | Số tiền hoàn (≤ số tiền gốc) |
| `currency`  | string | ✅ có      | ISO 4217, ví dụ `VND` |
| `reason`    | string | ✅ **CÓ**  | **MỚI ở v2.** Lý do hoàn tiền (tuân thủ quy định mới). 1–255 ký tự. |

> ⚠️ **Breaking change so với v1:** `reason` chuyển từ *không tồn tại* sang *bắt buộc*. Consumer chưa gửi `reason` sẽ nhận `400 Bad Request`.

### Ví dụ request

```json
POST /refunds
Content-Type: application/json
Authorization: Bearer <token-do-shell-cấp>

{
  "order_id": "ord_8842",
  "amount": 250000,
  "currency": "VND",
  "reason": "Khách hủy đặt phòng trong thời hạn miễn phí"
}
```

## Response — thành công (200)

```json
{
  "refund_id": "rf_10293",
  "status": "processing",
  "order_id": "ord_8842",
  "reason": "Khách hủy đặt phòng trong thời hạn miễn phí"
}
```

## Response — lỗi

| Mã    | Khi nào | Consumer phải làm gì |
|-------|---------|----------------------|
| `400` | Thiếu `reason` (hoặc field sai kiểu) | Hiển thị lỗi cho người dùng, **không** nuốt im lặng |
| `401` | Token thiếu / hết hạn | Yêu cầu shell cấp lại token |
| `409` | Đơn đã hoàn trước đó | Báo "đã hoàn", **không** thử lại |
| `422` | `amount` vượt số tiền gốc | Hiển thị lỗi số tiền |

### Ví dụ lỗi 400 (thiếu `reason`)

```json
{
  "error": "missing_required_field",
  "field": "reason",
  "message": "Field 'reason' is required since refund API v2 (compliance)."
}
```

## Lịch sử version

| Version | Ngày | Thay đổi | Loại |
|---------|------|----------|------|
| 1.0.0 | 2025-11-10 | API hoàn tiền ban đầu: `order_id`, `amount`, `currency`. **Không có** `reason`. | — |
| 2.0.0 | 2026-06-02 | **Thêm `reason` (bắt buộc).** v1 → `deprecated`, hạn gỡ `2026-07-01`. | **Breaking** |

## Migration từ v1 → v2

Consumer đang dùng v1 **phải thêm field `reason`** vào mọi lệnh gọi `/refunds` **trước `2026-07-01`**. Sau ngày đó, v1 bị gỡ và request thiếu `reason` sẽ trả `400`.

- Booking: theo dõi qua [`STORY-001`](../docs/product-docs/04-delivery/stories/STORY-001-booking-pass-refund-reason.md).
- Wallet: tạo story migration tương ứng (ngoài phạm vi golden thread này).

## Ghi chú — contract này chặn "sự cố Minh" của Lesson 1 thế nào

Ở Lesson 1, một đội thêm `reason` rồi sửa code + test, nhưng **tài liệu API sống trên wiki, không ai đụng**. Engineer đội Booking đọc tài liệu cũ, gọi API thiếu `reason`, gây lỗi dây chuyền cuối tuần.

Contract này bịt kín lỗ hổng đó vì nó:

1. **Có version trong Git** — `reason` xuất hiện là một commit, không phải một trang wiki bị ghi đè im lặng.
2. **Buộc review của consumer** — `CODEOWNERS` gán Booking + Wallet vào PR đổi contract; họ *biết trước khi* thay đổi thành sự thật.
3. **Được CI kiểm** — pipeline đối chiếu code provider *thật sự* từ chối request thiếu `reason` (xem [`validate.yml`](../.github/workflows/validate.yml)). Nếu code và contract lệch, CI đỏ *trước khi* merge.

Đó là khác biệt giữa "tài liệu là ghi chú tùy hứng" và "tài liệu là hợp đồng có hiệu lực".
