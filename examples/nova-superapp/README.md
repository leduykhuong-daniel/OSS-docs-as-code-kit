---
title: "Ví dụ hoàn chỉnh — NovaApp Super-App Documentation-as-Code"
status: published
owner: Core team (docs-as-code kit)
language: vi
maps_to: docs/lessons/fundamentals/lesson-6-capstone-super-app.md
---

# Ví dụ hoàn chỉnh — NovaApp Super-App (Documentation-as-Code)

> Đây là **phiên bản đã điền đầy đủ** của chiến lược mô tả trong [Lesson 6 — Capstone](../../docs/lessons/fundamentals/lesson-6-capstone-super-app.md). Bạn mở thư mục này ra để *học bằng cách đọc một repo thật* thay vì đọc lý thuyết. Mọi thứ ở đây là **super-app hư cấu NovaApp** với 4 mini-app generic: **Payments** (thanh toán/QR), **Booking** (đặt chỗ), **Wallet** (ví), **Rewards** (điểm thưởng) — cùng một **BFF** (Backend-for-Frontend, cổng API dùng chung) do đội super-app sở hữu.

## 1. Đây là gì

Một super-app *(siêu ứng dụng chứa nhiều mini-app bên trong)* tài liệu hóa theo phương pháp docs-as-code. Repo này cho thấy:

- **Cấu trúc repo** đầy đủ: `shell/`, `bff/`, `mini-apps/`, `contracts/`, `docs/product-docs/`.
- **BFF** *(Backend-for-Frontend)* — tầng API dùng chung do đội super-app sở hữu; API hoàn tiền sống ở đây thay vì trong một mini-app riêng lẻ.
- **Contract** *(hợp đồng API giữa các đội)* là tầng trung tâm chống doc drift.
- **Chuỗi product-docs** BRD → PRD → FR/NFR → ADR → Epic → Story → Test, có **ma trận traceability** *(truy vết liên kết)*.

## 2. Golden thread — sợi chỉ vàng (điều quan trọng nhất)

Để học hiệu quả, **đừng đọc tản mạn**. Hãy đi theo *một* tính năng duy nhất chảy xuyên toàn bộ chuỗi:

> **Tính năng:** *"Refund API phải có trường bắt buộc `reason`"* — lý do hoàn tiền, để tuân thủ một quy định mới.

Đây đúng là **câu chuyện Minh** của Lesson 1: một engineer đội Booking gọi API hoàn tiền thiếu trường `reason` vì tài liệu lỗi thời, gây lỗi dây chuyền. Trong repo này, ta cho thấy chiến lược docs-as-code khiến sự cố đó *bị chặn ngay tại review và CI*.

API hoàn tiền thuộc **BFF** (đội super-app) — không thuộc Payments — vì đây là nghiệp vụ dùng chung cho nhiều mini-app (Booking, Wallet).

**Cách nghiên cứu — chọn một trong hai lối:**

| Lối vào | Bắt đầu ở | Phù hợp khi |
|---------|-----------|-------------|
| **A. Đi xuôi dòng (khuyến nghị)** | [`docs/product-docs/00-discovery/brd/BRD-001-refund-compliance.md`](docs/product-docs/00-discovery/brd/BRD-001-refund-compliance.md) → theo `downstream:` từng bước | Bạn muốn hiểu *vì sao* tính năng tồn tại trước khi xem nó được build |
| **B. Nhảy quanh** | [`docs/product-docs/traceability/TRACE-matrix.md`](docs/product-docs/traceability/TRACE-matrix.md) | Bạn muốn thấy bức tranh tổng thể rồi nhảy tới artifact bất kỳ |

Mỗi artifact có khối `traceability:` trong frontmatter với `upstream` (lên nguồn) và `downstream` (xuống đích). Bạn cứ bám theo các ID đó là không lạc.

## 3. Sơ đồ golden thread (traceability)

```mermaid
flowchart TD
    BRD["BRD-001<br/>Refund compliance<br/>(nghiệp vụ)"] --> PRD["PRD-001<br/>Refunds<br/>(sản phẩm)"]
    PRD --> FR["FR-001<br/>Refund cần field reason"]
    PRD --> NFR["NFR-001<br/>Refund latency p95"]
    FR --> ADR["ADR-001<br/>Make reason REQUIRED<br/>(quyết định thiết kế)"]
    FR --> CON["CONTRACT<br/>bff-refund v2<br/>(ranh giới giữa đội)"]
    ADR --> CON
    FR --> EPIC["EPIC-001<br/>Refund compliance"]
    NFR --> EPIC
    EPIC --> STORY["STORY-001<br/>Booking gửi reason"]
    FR --> STORY
    STORY --> TEST["TEST-001<br/>Refund reason<br/>(Given/When/Then)"]
    NFR --> TEST
    CON -. "BFF cung cấp" .-> BFFAPI["bff/docs/refund-api.md"]
    CON -. "Booking tiêu dùng" .-> BOOKINT["booking/docs/refund-integration.md"]
```

## 4. Bản đồ cây thư mục

```
nova-superapp/
├── README.md                      ← bạn đang ở đây
├── shell/docs/                    vỏ super-app: host + điều hướng mini-app
├── bff/docs/refund-api.md         ★ BFF provider của contract refund
├── mini-apps/
│   ├── payments/docs/             mini-app thanh toán/QR (không còn sở hữu refund)
│   ├── booking/docs/refund-integration.md  ★ consumer của contract refund
│   ├── wallet/docs/               consumer thứ hai (ngắn gọn)
│   └── rewards/docs/              mini-app độc lập (ngắn gọn)
├── contracts/
│   ├── bff-refund.contract.md         ★ SSOT của API hoàn tiền (v2, có reason, provider: BFF)
│   └── shell-to-miniapp.contract.md   hợp đồng shell ↔ mini-app
├── docs/product-docs/             chuỗi BRD→Test ĐÃ ĐIỀN cho golden thread
│   └── traceability/TRACE-matrix.md     ma trận liên kết mọi ID
├── .github/workflows/validate.yml CI minh hoạ
└── CODEOWNERS                      gán owner theo mini-app + contract
```

> 📌 **Phạm vi có chủ đích:** ví dụ này tập trung vào *golden thread*, nên trong `docs/product-docs/` chỉ điền các stage trên đường đi của sợi chỉ (discovery → product → requirements → design/ADR → delivery). Các stage như `architecture/`, `ux/`, `research/`, `roadmap/`, `product-brief/` được lược bớt cho gọn — xem đầy đủ ở [`templates/product-docs/`](../../templates/product-docs/). Hai mini-app Wallet + Rewards cố ý để ngắn gọn vì không nằm trên golden thread.

## 5. Map tới Lesson 6

| Phần Lesson 6 | Artifact tương ứng trong ví dụ này |
|---------------|-------------------------------------|
| §2 Cấu trúc repo | `shell/`, `bff/`, `mini-apps/`, `contracts/`, `docs/` |
| §3 Contract-first | [`contracts/bff-refund.contract.md`](contracts/bff-refund.contract.md) |
| §4 Git strategy | [`CODEOWNERS`](CODEOWNERS) |
| §5 CI/CD | [`.github/workflows/validate.yml`](.github/workflows/validate.yml) |
| §6 Traceability | [`docs/product-docs/traceability/TRACE-matrix.md`](docs/product-docs/traceability/TRACE-matrix.md) |
| §8 Case study end-to-end | Toàn bộ chuỗi `docs/product-docs/` (golden thread) |

## 6. Quy ước nhất quán (consistency rules)

- ID chảy theo đúng thứ tự: **BRD-001 → PRD-001 → FR-001 (+NFR-001) → EPIC-001 → STORY-001 → TEST-001**, với **ADR-001** dẫn dắt thiết kế và **contract `bff-refund`** là artifact giao diện.
- Contract `bff-refund` **v2** là **single source of truth** *(nguồn chân lý duy nhất)* — cả `bff/docs/refund-api.md` và `booking/docs/refund-integration.md` đều trỏ về nó, không bản nào tự mô tả lại field để tránh lệch (drift).
- **BFF** (đội super-app) là provider của refund API. Mini-app Payments vẫn tồn tại (thanh toán/QR) nhưng không còn sở hữu contract refund.

> **Lưu ý về layout:** ví dụ này cố ý dùng cấu trúc *đơn giản hoá* để golden thread dễ theo — product-docs đặt ở `docs/product-docs/` cấp super-app và contract để phẳng (`contracts/bff-refund.contract.md`). [Lesson 6 §2.1](../../docs/lessons/fundamentals/lesson-6-capstone-super-app.md) trình bày layout **đầy đủ-quy mô** cho đội lớn (product-docs lồng trong từng mini-app, `contracts/bff/refund-v1.md` + `refund-v2.md`). Cả hai đều hợp lệ — bắt đầu phẳng, tách subfolder khi quy mô tăng.

<!-- -->

> Đây là tài liệu mẫu để học. Mọi tên đội (`@team-payments`...) là placeholder. CI ở đây là minh hoạ — GitHub chỉ chạy `.github/` ở gốc repo thật, không phải trong thư mục ví dụ này.
