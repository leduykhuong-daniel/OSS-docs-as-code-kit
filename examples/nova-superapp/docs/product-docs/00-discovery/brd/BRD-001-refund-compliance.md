---
id: BRD-001
title: "Tuân thủ quy định lưu lý do hoàn tiền"
status: approved          # draft | in-review | approved | superseded
owner: "Business Analyst (super-app, Platform)"
created: "2026-05-15"
updated: "2026-06-02"
stakeholders:
  - Sponsor (Giám đốc tuân thủ)
  - Business owner (Trưởng Payments)
traceability:
  upstream:
    - "Yêu cầu tuân thủ — quy định mới về hoàn tiền"
  downstream:
    - PRD-001-refunds
---

# BRD-001: Tuân thủ quy định lưu lý do hoàn tiền

## 1. Business problem

> Một **quy định mới** yêu cầu mọi giao dịch hoàn tiền phải lưu **lý do** để phục vụ kiểm toán. API hoàn tiền hiện tại của NovaApp (Payments) **không thu thập lý do** → NovaApp đối mặt rủi ro tuân thủ và có thể bị phạt. Đây là bài toán *nghiệp vụ*, chưa nói gì tới API hay field.

## 2. Goals

- 100% giao dịch hoàn tiền lưu được **lý do hợp lệ**, trước hạn quy định.
- Không giao dịch hoàn tiền nào lọt qua mà thiếu lý do.

## 3. Scope

**In scope**
- Thu thập + lưu lý do cho *mọi* lệnh hoàn tiền qua API hoàn tiền của BFF.
- Mọi mini-app gọi hoàn tiền (Booking, Wallet) phải cung cấp lý do.

**Out of scope**
- Báo cáo kiểm toán định kỳ (một sáng kiến riêng).
- Hoàn tiền thủ công ngoài app (kênh khác).

## 4. Stakeholders

| Stakeholder | Role | Interest |
|-------------|------|----------|
| Giám đốc tuân thủ | Sponsor | Tránh rủi ro pháp lý / phạt |
| Trưởng super-app (Platform) | Business owner | Sở hữu API hoàn tiền (BFF) |
| Trưởng Booking | Consumer | Đội gọi hoàn tiền nhiều nhất |

## 5. Success metrics

| Metric | Baseline | Target | How measured |
|--------|----------|--------|--------------|
| % giao dịch hoàn tiền có lý do | 0% | 100% | Log BFF / dashboard tuân thủ |
| Số request hoàn tiền thiếu lý do lọt production | (chưa đo) | 0 | CI contract check + monitor |

## 6. Constraints & assumptions

- **Constraints:** Phải xong trước hạn quy định `2026-07-01`. Là **breaking change** với consumer.
- **Assumptions:** Mọi lệnh hoàn tiền đều đi qua API hoàn tiền của BFF (không có kênh ngầm).

## 7. Open questions

- Lý do là văn bản tự do hay danh sách cố định? → giải quyết ở PRD.

---
**Downstream:** [`PRD-001`](../../01-product/prd/PRD-001-refunds.md)
