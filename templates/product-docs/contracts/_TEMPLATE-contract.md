---
id: CONTRACT-<provider>-<api>
title: <Tên API> Contract
version: 1.0.0                    # semver: thêm trường bắt buộc = MAJOR (breaking)
status: draft                    # draft | active | deprecated
provider: <provider>             # ai cung cấp (ví dụ: bff, shell, payments)
consumers: [<consumer-a>, <consumer-b>]   # ai tiêu dùng — dùng cho CODEOWNERS
supersedes: <none | x.y.z>       # phiên bản trước (nếu là bản thay thế)
owner: "<đội/role sở hữu provider>"
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
traceability:
  upstream:
    - FR-001-<slug>
    - BRD-001-<slug>
  consumed_by:
    - <provider>/docs/<api>-api.md
    - mini-apps/<consumer>/docs/<api>-integration.md
---

# Contract — <Tên API> (v<MAJOR>)

> ★ Đây là **single source of truth** cho API này. Tài liệu provider và tài liệu consumer đều **trỏ về file này** — không bản nào tự mô tả lại danh sách trường, để tránh lệch (drift).

## Endpoint

`<METHOD> /<path>`

## Request — các trường

| Trường       | Kiểu   | Bắt buộc | Ghi chú |
|--------------|--------|----------|---------|
| `<field_1>`  | string | ✅ có     | <mô tả> |
| `<field_2>`  | number | ⬜ không  | <mô tả; ghi default nếu có> |

_Ví dụ (NovaApp):_ contract `bff-refund` v2 đánh dấu `reason` là `✅ **CÓ**` kèm cảnh báo "Breaking change so với v1".

## Response — thành công (200)

```json
{ "<id_field>": "...", "status": "..." }
```

## Response — lỗi

| Mã    | Khi nào | Consumer phải làm gì |
|-------|---------|----------------------|
| `400` | <thiếu trường bắt buộc / sai kiểu> | Hiển thị lỗi, **không** nuốt im lặng |
| `409` | <xung đột / đã xử lý> | <hành động> |

## Lịch sử version

| Version | Ngày | Thay đổi | Loại |
|---------|------|----------|------|
| 1.0.0   | <YYYY-MM-DD> | Phiên bản đầu. | — |

## Migration (chỉ khi có breaking change)

> Consumer đang dùng v<cũ> phải <thay đổi cần làm> trước **<hạn YYYY-MM-DD>**. Sau hạn, v<cũ> bị gỡ và request kiểu cũ sẽ trả `400`.

<!-- Hướng dẫn: thêm trường BẮT BUỘC luôn là breaking change → bump MAJOR (v1 → v2),
     đánh dấu bản cũ status: deprecated + ghi hạn migration ở đây. Xem Lesson 3B §4-5. -->
