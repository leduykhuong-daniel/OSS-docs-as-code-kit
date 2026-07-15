# Epics

## Vai trò

Một Epic là **một khối công việc lớn** gom nhóm các User Story liên quan hướng tới một kết quả duy nhất. Nó là cầu nối giữa các yêu cầu và những Story chi tiết mà đội ngũ thực thi, giữ cho mục tiêu luôn mạch lạc xuyên suốt một sprint hoặc đợt phát hành.

> EN: An epic groups related user stories toward one outcome.

## Chứa gì

- [`EPIC-001-refund-compliance.md`](EPIC-001-refund-compliance.md) — Epic bắt buộc trường `reason` trong luồng hoàn tiền của NovaApp: gom nhóm công việc cập nhật contract API, sửa mini-app Booking gọi API này, và bổ sung test kiểm chứng. Hiện thực [`FR-001`](../../02-requirements/functional/FR-001-refund-reason.md) theo định hướng [`ADR-001`](../../03-design/adr/ADR-001-make-refund-reason-required.md).

## Truy vết (Upstream/Downstream)

- **Upstream:** **FR/NFR** ([`../../02-requirements/`](../../02-requirements/README.md)); định hướng bởi **ADR** ([`../../03-design/adr/`](../../03-design/adr/README.md)).
- **Downstream:** Phân rã thành **User Story** trong [`../stories/`](../stories/README.md).

## Template tham chiếu

[`../../../../../../../templates/product-docs/04-delivery/epics/README.md`](../../../../../../templates/product-docs/04-delivery/epics/README.md)

## Người sở hữu

**Quản lý Sản phẩm / Product Manager — Delivery Lead**.
