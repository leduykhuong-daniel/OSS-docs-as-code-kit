# Kiến trúc Tài liệu Sản phẩm (Product Documentation Architecture)

Một **kiến trúc product-docs (tài liệu sản phẩm)** sao chép được, độc lập công cụ (tool-agnostic), dành cho các nhóm làm docs-as-code (viết tài liệu như viết mã). Thả nó vào thư mục `docs/` của bất kỳ repository nào và bạn có ngay một cấu trúc được đánh số, truy vết được (traceable), dẫn dắt một ý tưởng đi từ khám phá cho tới khâu phủ kiểm thử — với mỗi thư mục tự ghi chú vai trò, người sở hữu và vị trí của nó trong chuỗi truy vết (traceability).

> EN: A copyable, tool-agnostic product-docs architecture for docs-as-code teams.

Mọi ví dụ đều dùng một **super-app giả định tên "NovaApp"** với các mini-app chung chung (Payments, Booking, Wallet, Rewards). Các pattern (khuôn mẫu) ở đây là pattern super-app phổ biến trong ngành (công khai từ các hệ sinh thái kiểu Grab/Gojek/WeChat) và không chứa thông tin độc quyền nào.

---

## Cây thư mục (mỗi thư mục một dòng vai trò)

```
product-docs/
├── 00-discovery/        # Vì sao ta xây cái này? Nhu cầu kinh doanh thô + nghiên cứu.
│   ├── brd/             # Business Requirements Documents ("cái gì & vì sao" từ phía nghiệp vụ).
│   └── research/        # Nghiên cứu người dùng/thị trường cấp nguồn cho khám phá.
├── 01-product/          # Ta xây sản phẩm gì? Brief, PRD, roadmap.
│   ├── product-brief/   # Định hình sản phẩm trong một trang, trước PRD đầy đủ.
│   ├── prd/             # Product Requirements Documents (đặc tả sản phẩm).
│   └── roadmap/         # Góc nhìn theo thời gian: cái gì ra mắt khi nào.
├── 02-requirements/     # Yêu cầu chính xác dẫn xuất từ PRD.
│   ├── functional/      # Functional Requirements (hành vi hệ thống phải thể hiện).
│   └── non-functional/  # Non-Functional Requirements (hiệu năng, bảo mật, v.v.).
├── 03-design/           # Ta sẽ xây thế nào? Kiến trúc, quyết định, UX.
│   ├── architecture/    # Tài liệu kiến trúc hệ thống/giải pháp.
│   ├── adr/             # Architecture Decision Records.
│   └── ux/              # Luồng UX, wireframe, đặc tả tương tác.
├── 04-delivery/         # Công việc được chia nhỏ và kiểm chứng thế nào?
│   ├── epics/           # Khối công việc lớn gom nhóm các Story liên quan.
│   ├── stories/         # User Story — đơn vị bàn giao.
│   └── test-plans/      # Test plan và test case kiểm định yêu cầu.
├── traceability/        # Ma trận đầu-cuối liên kết mọi tầng với nhau.
└── contracts/           # Hợp đồng API giữa các đội (provider ↔ consumer). Xem Lesson 3B.
```

---

## Chuỗi truy vết (Traceability chain)

Ý tưởng cốt lõi: mỗi tài liệu liên kết **upstream** (đến từ đâu — phía trước) và **downstream** (cấp nguồn cho cái gì — phía sau). Thiết kế (architecture + ADR) định hướng cho khâu bàn giao thay vì nằm trên dòng chảy tuyến tính.

```mermaid
flowchart LR
    BRD[BRD<br/>00-discovery] --> PRD[PRD<br/>01-product]
    PRD --> FR[Functional Req<br/>02-requirements]
    PRD --> NFR[Non-Functional Req<br/>02-requirements]
    FR --> EPIC[Epic<br/>04-delivery]
    NFR --> EPIC
    EPIC --> STORY[User Story<br/>04-delivery]
    STORY --> TEST[Test Plan / Case<br/>04-delivery]

    DESIGN[Architecture + ADR<br/>03-design] -.informs.-> EPIC
    DESIGN -.informs.-> STORY

    RESEARCH[Research<br/>00-discovery] -.feeds.-> BRD
    UX[UX<br/>03-design] -.informs.-> STORY
```

**Chuỗi tuyến tính:** `BRD → PRD → FR / NFR → Epic → User Story → Test`
**Xuyên suốt (cross-cutting):** Thiết kế (`architecture` + `adr`) và `ux` định hướng cho khâu bàn giao; `research` cấp nguồn cho khám phá.

---

## Cách dùng

1. **Sao chép** thư mục `product-docs/` này vào thư mục `docs/` của repository của bạn (ví dụ `docs/product-docs/`).
2. **Xóa** những tầng hoặc thư mục con bạn không cần — cấu trúc vẫn suy giảm một cách duyên dáng (degrades gracefully).
3. **Bắt đầu tại `00-discovery/`**: ghi nhận nhu cầu kinh doanh vào một BRD, rồi tiến dần sang phải qua các thư mục được đánh số khi ý tưởng chín dần.
4. **Sao chép một `_TEMPLATE-*.md`** trong thư mục liên quan, đổi tên theo quy ước đặt tên của thư mục đó, rồi điền vào các chỗ trống.
5. **Duy trì `traceability/`** như tấm bản đồ duy nhất liên kết BRD → PRD → FR/NFR → Epic → Story → Test.

Mỗi thư mục có `README.md` riêng mô tả vai trò, chứa gì, quy ước đặt tên, liên kết truy vết, template và vai trò sở hữu.

---

## Lý do đánh số

Các tiền tố `00 → 04` mã hóa **dòng chảy SDLC** (Software Development Life Cycle — vòng đời phát triển phần mềm), để các thư mục sắp xếp theo đúng thứ tự vòng đời trên đĩa và trong mọi cây tệp:

| Tiền tố | Giai đoạn | Câu hỏi được trả lời |
|--------|-------|-------------------|
| `00`   | Discovery (Khám phá)     | Vì sao ta xây cái này? |
| `01`   | Product (Sản phẩm)       | Sản phẩm nào giải quyết nó? |
| `02`   | Requirements (Yêu cầu)  | Chính xác nó phải làm gì? |
| `03`   | Design (Thiết kế)        | Ta sẽ xây nó thế nào? |
| `04`   | Delivery (Bàn giao)      | Nó được xây và kiểm chứng thế nào? |
| `traceability/` | Cross-cutting (Xuyên suốt) | Mọi thứ liên kết đầu-cuối ra sao? |
| `contracts/` | Cross-cutting (Xuyên suốt) | Hợp đồng API giữa các đội — giao kèo provider ↔ consumer (Lesson 3B). |

Số thứ tự được dự trữ tới `05`, để các nhóm có thể chèn thêm một giai đoạn (ví dụ `05-operations/`) mà không cần đánh số lại các thư mục hiện có.
