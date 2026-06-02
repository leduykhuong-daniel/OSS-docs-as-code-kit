# Thuật ngữ (Glossary)

> Bảng thuật ngữ cho toàn bộ giáo trình. Nhiều khái niệm là **English-native** — tiếng Việt không có từ tương đương phổ biến. Quy ước: **giữ thuật ngữ tiếng Anh**, kèm giải thích tiếng Việt. Các bài học trỏ về đây.

## Quy ước trình bày thuật ngữ

| Loại | Cách viết lần đầu xuất hiện | Ví dụ |
|---|---|---|
| Khái niệm English-native, không có từ Việt phổ biến | **English** + *(giải thích tiếng Việt)* | **documentation rot** *(tài liệu cũ dần, lệch khỏi code)* |
| Có từ Việt rõ ràng | Dùng tiếng Việt | "đồng bộ", "đội", "tài liệu" |
| Acronym / chuẩn ngành | Giữ tiếng Anh | BRD, PRD, CI, PR, API |

## Bảng thuật ngữ

| Thuật ngữ | Giải thích (tiếng Việt) |
|---|---|
| **Documentation-as-Code** | Coi tài liệu như mã nguồn: viết plain text (Markdown), lưu trong Git, review qua pull request, kiểm tra bằng CI. |
| **documentation rot** | Tình trạng tài liệu cũ dần và lệch khỏi code/thực tế, do không được cập nhật cùng nhịp với code. |
| **doc drift** | Sự lệch pha giữa tài liệu và code; gần nghĩa documentation rot, nhấn vào khoảng cách lệch ngày càng tăng. |
| **single source of truth (SSOT)** | Nguồn chân lý duy nhất — một nơi được coi là đúng nhất cho một thông tin, để tránh mâu thuẫn giữa nhiều bản sao. |
| **traceability** | Khả năng truy vết — lần theo một yêu cầu từ BRD → PRD → FR → User Story → Test và ngược lại. |
| **contract** (API contract) | Hợp đồng giao tiếp giữa hai phía (ví dụ shell ↔ mini-app): quy định interface/định dạng dữ liệu, được versioned như tài liệu. |
| **contract-first** | Cách làm: định nghĩa contract trước, rồi code và tài liệu bám theo nó. |
| **super-app** | Siêu ứng dụng — một ứng dụng lớn chứa nhiều mini-app bên trong. |
| **mini-app** | Ứng dụng nhỏ chạy bên trong super-app, thường do một đội riêng phụ trách. |
| **shell** | Lớp vỏ / host dùng chung mà các mini-app chạy bên trên. |
| **frontmatter** | Khối metadata YAML ở đầu file Markdown, nằm giữa hai dòng `---`. |
| **pull request (PR)** | Đề nghị gộp thay đổi — cơ chế để đồng đội review trước khi nhập vào nhánh chính. |
| **commit** | Một lần ghi nhận thay đổi vào lịch sử Git. |
| **CI / CD** | Continuous Integration / Continuous Delivery — hệ thống tự chạy kiểm tra và phát hành mỗi khi có thay đổi. |
| **CODEOWNERS** | File khai báo ai sở hữu (và tự được gán review) cho từng mảng file trong repo. |
| **BRD** | Business Requirements Document — tài liệu yêu cầu nghiệp vụ (vì sao xây). |
| **PRD** | Product Requirements Document — tài liệu yêu cầu sản phẩm (xây cái gì). |
| **FR / NFR** | Functional / Non-Functional Requirements — yêu cầu chức năng / phi chức năng. |
| **monorepo** | Một repo chứa nhiều thành phần (vd shell + nhiều mini-app + contracts + docs). |
| **Diffable** | Tính chất "so sánh được khác biệt" — Git chỉ ra chính xác dòng nào thêm/xoá giữa hai phiên bản (plain text có, file nhị phân không). |
| **Greppable** | Tính chất "tìm được bằng grep" — nội dung là plain text nên công cụ dòng lệnh quét toàn văn được trong tích tắc. |
| **scope creep** | Phình phạm vi — hiện tượng xây thứ ngoài yêu cầu gốc mà không có sự đồng ý chính thức; traceability giúp phát hiện sớm. |
| **Diátaxis** | Khung tổ chức tài liệu thành bốn loại: *tutorial* (hướng dẫn học), *how-to* (hướng dẫn làm), *reference* (tra cứu), *explanation* (giải thích lý do). Xem diataxis.fr. |
| **Conventional Commits** | Quy ước viết commit message dạng `type(scope): mô tả` (vd `docs(booking): ...`) để lịch sử Git đọc được + tự sinh changelog. |
| **branch protection** | Cấu hình GitHub buộc mọi thay đổi vào nhánh chính phải qua PR + ≥1 duyệt + CI xanh, kể cả maintainer. |
| **BDFL-hybrid** | Mô hình quản trị: một lead tin cậy + core team có quyền ghi, người ngoài đóng góp qua PR công khai. |
| **docs site** | Trang web tài liệu sinh từ Markdown (vd VitePress, Docusaurus) — chỉ dựng khi tài liệu nhiều và cần người ngoài đội tra cứu. |
