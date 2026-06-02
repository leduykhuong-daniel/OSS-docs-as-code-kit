---
title: "Contracts — hợp đồng API giữa các đội NovaApp"
status: published
owner: "Core team (BDFL-hybrid)"
language: vi
---

# Contracts — hợp đồng API giữa các đội

> Một **contract** *(hợp đồng API)* là tài liệu mô tả giao kèo của một API giữa **provider** (bên cung cấp) và **consumer** (bên tiêu dùng): endpoint nào, nhận trường gì, trường nào bắt buộc, trả về gì, lỗi ra sao. Trong super-app nhiều đội, contract là **artifact docs-as-code bắt buộc** — vì hai đội không đọc *code* của nhau, họ đọc *contract* của nhau.

## 1. Vì sao contracts đứng riêng một tầng

`contracts/` không thuộc về một mini-app nào. Nó là **ranh giới** giữa các đội. Đây là phần khác biệt cốt lõi giữa một dự án đơn lẻ và một super-app: cái mà ở dự án đơn lẻ là "API ngầm giữa các module" thì ở super-app phải *hiện ra thành tài liệu có version*.

## 2. Các contract trong repo này

| Contract | Provider | Consumers | Vai trò |
|----------|----------|-----------|---------|
| [`payments-refund.contract.md`](payments-refund.contract.md) | Payments | Booking, Wallet | ★ API hoàn tiền — trung tâm golden thread |
| [`shell-to-miniapp.contract.md`](shell-to-miniapp.contract.md) | Shell | tất cả mini-app | Vòng đời + điều hướng + auth handshake |

## 3. Vòng đời một contract

```mermaid
flowchart LR
    DRAFT["draft<br/>(provider đề xuất)"] --> REVIEW["review<br/>(consumer góp ý qua PR)"]
    REVIEW --> ACTIVE["active<br/>(đã merge, code phải khớp)"]
    ACTIVE --> CHANGE{"cần đổi?"}
    CHANGE -- "non-breaking<br/>(thêm field optional)" --> MINOR["bump minor"]
    CHANGE -- "breaking<br/>(thêm field bắt buộc)" --> MAJOR["version mới (v1→v2)<br/>bản cũ deprecated"]
    MINOR --> ACTIVE
    MAJOR --> DEPRECATED["deprecated<br/>(có hạn gỡ)"]
    DEPRECATED --> REMOVED["removed"]
```

**Quy tắc vàng:** *thêm một field bắt buộc luôn là **breaking change**.* Đây chính xác là điều mà sự cố Minh (Lesson 1) đã coi nhầm là "sửa nội bộ" — và contract-first buộc gọi đúng tên nó, kích hoạt quy trình thông báo consumer.

## 4. Ai sở hữu cái gì

| Hành động | Owner |
|-----------|-------|
| Định nghĩa + tiến hóa contract | Đội **provider** |
| Review trước khi contract đổi | Đội **consumer** (gán tự động qua `CODEOWNERS`) |
| Chuẩn chung cho mọi contract | Core team |

## 5. Quy ước

- Tên file: `<provider>-<resource>.contract.md`.
- Frontmatter bắt buộc: `id`, `version` (semver), `provider`, `consumers`, `status`, `traceability`.
- Breaking change → version mới + `supersedes` + `migration` + hạn migration rõ ràng.
