---
id: NFR-001
title: <Short non-functional requirement name>
status: draft            # draft | approved | implemented | verified | deprecated
owner: <Tech Lead / Architect name / role>
category: performance    # performance | security | scalability | availability | usability | maintainability | compliance
priority: must           # must | should | could | wont
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
traceability:
  upstream:
    - PRD-001-<slug>
  downstream:
    - TEST-001-<slug>
---

# NFR-001: <Short non-functional requirement name>

## Category
> One of: performance / security / scalability / availability / usability / maintainability / compliance.

_Example (NovaApp):_ Performance.

## Metric
> The measurable quantity this requirement governs.

_Example:_ p95 latency of the Wallet top-up confirmation API.

## Target
> The threshold that must be met. Be specific and measurable.

_Example:_ p95 ≤ 800 ms under 500 concurrent top-up requests.

## Rationale
> Why this target matters — business or technical justification.

_Example:_ Top-up is on the critical path to Payments; slow confirmation drives abandonment.

## Measurement / verification
- **How measured:** <tool / load test / monitoring dashboard>
- **Verified by:** TEST-001-<slug>
