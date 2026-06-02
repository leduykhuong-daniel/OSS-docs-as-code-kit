---
id: PRD-001
title: "Refunds — thu thập lý do hoàn tiền"
status: approved          # draft | in-review | approved | shipped | superseded
owner: "Product Manager (Payments)"
created: "2026-05-18"
updated: "2026-06-02"
traceability:
  upstream:
    - BRD-001-refund-compliance
  downstream:
    - FR-001-refund-reason
    - NFR-001-refund-latency
---

# PRD-001: Refunds — thu thập lý do hoàn tiền

## 1. Overview

> Bổ sung bước **"ghi lý do hoàn tiền"** vào luồng hoàn tiền của NovaApp. Mọi lệnh hoàn tiền — dù khởi phát từ Booking (hủy đặt chỗ) hay Wallet — đều phải kèm một lý do, được API Payments lưu lại cho kiểm toán.

## 2. Problem

Truy tới [`BRD-001`](../../00-discovery/brd/BRD-001-refund-compliance.md): quy định mới buộc lưu lý do hoàn tiền; API hiện tại không thu thập → rủi ro tuân thủ.

## 3. Goals & non-goals

**Goals**
- Mọi request hoàn tiền mang theo lý do *bắt buộc*.
- Provider (Payments) từ chối request thiếu lý do.

**Non-goals**
- Phân loại / chuẩn hóa lý do thành mã (giai đoạn sau).
- Giao diện báo cáo kiểm toán.

## 4. User personas

| Persona | Description | Key need |
|---------|-------------|----------|
| Engineer đội Booking | Người tích hợp API hoàn tiền | Biết *chính xác* field nào bắt buộc |
| Giám đốc tuân thủ | Người chịu trách nhiệm audit | Mọi hoàn tiền đều có lý do |

## 5. Requirements summary

| Ref | Summary | Type | Links |
|-----|---------|------|-------|
| R1 | Refund request phải có field `reason` bắt buộc | Functional | [`FR-001-refund-reason`](../../02-requirements/functional/FR-001-refund-reason.md) |
| R2 | API hoàn tiền giữ p95 latency dù thêm validate | Non-functional | [`NFR-001-refund-latency`](../../02-requirements/non-functional/NFR-001-refund-latency.md) |

## 6. Success metrics

| Metric | Baseline | Target | How measured |
|--------|----------|--------|--------------|
| % hoàn tiền có lý do | 0% | 100% | Log Payments |
| p95 latency `/refunds` | ~600 ms | ≤ 800 ms | Dashboard APM |

## 7. Dependencies & assumptions

- Phụ thuộc: contract [`payments-refund`](../../../../contracts/payments-refund.contract.md) phải bump v2 (breaking).
- Giả định: Booking + Wallet là consumer duy nhất của `/refunds`.

## 8. Open questions

- Lý do tự do hay enum? → quyết định ở [`ADR-001`](../../03-design/adr/ADR-001-make-refund-reason-required.md).

## 9. Links to requirements

- Functional: [`FR-001-refund-reason`](../../02-requirements/functional/FR-001-refund-reason.md)
- Non-functional: [`NFR-001-refund-latency`](../../02-requirements/non-functional/NFR-001-refund-latency.md)
