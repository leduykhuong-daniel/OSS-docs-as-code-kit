# Contracts (Hợp đồng API giữa các đội)

## Vai trò

Một **contract** (hợp đồng API) mô tả **giao kèo của một API giữa bên cung cấp (provider) và bên tiêu dùng (consumer)**: endpoint, các trường request (trường nào *bắt buộc*), response, mã lỗi, và migration. Khác với tài liệu *bên trong* một mini-app (chuỗi BRD→Test), contract sống ở **ranh giới giữa các đội** — đúng chỗ "sự cố Minh" (Lesson 1) xảy ra. Đây là tài liệu *bắt buộc hiện ra thành văn bản* khi nhiều đội phụ thuộc nhau.

> EN: A contract documents the API agreement between a provider and its consumers, versioned and reviewed like code.

## Chứa gì

- Mỗi API chạm ranh giới giữa các đội một tệp contract.
- 5 phần bắt buộc: định danh + version · provider + consumers · request (đánh dấu trường bắt buộc) · response + lỗi · migration.
- Contract là **source of truth**: tài liệu provider và consumer đều trỏ về nó, không tự mô tả lại trường.

## Quy ước đặt tên & vị trí

- **Phẳng** (ít contract): `contracts/<provider>-<api>.contract.md` — ví dụ `bff-refund.contract.md`.
- **Subfolder theo provider** (nhiều contract/phiên bản): `contracts/<provider>/<api>-v<N>.md`.
- Đặt thư mục `contracts/` ở **gốc repo**, tách khỏi mini-app (vì nó là ranh giới giữa các đội).
- Mặc định để contract **trong monorepo cạnh code** (để "docs + code cùng PR" tự nhiên). Chi tiết trade-off: **Lesson 3B §3**.

## Versioning

Thêm trường *bắt buộc* **luôn** là breaking change → bump **MAJOR** (v1 → v2), bản cũ `status: deprecated` + hạn migration. Thêm trường *optional* = non-breaking → bump **MINOR**. Xem **Lesson 3B §4**.

## Template

[`_TEMPLATE-contract.md`](_TEMPLATE-contract.md)

## Người sở hữu

**Đội provider** (đội cung cấp API) sở hữu + tiến hóa contract; **đội consumer** được mời review mỗi khi contract đổi (cơ chế `CODEOWNERS` — Lesson 4).
