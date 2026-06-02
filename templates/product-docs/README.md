# Product Documentation Architecture

A copyable, tool-agnostic **product-docs architecture** for docs-as-code teams. Drop it into any repository's `docs/` folder and you get a numbered, traceable structure that walks an idea from discovery all the way to test coverage — with every folder self-documenting its role, owner, and place in the traceability chain.

> VI: Một kiến trúc tài liệu sản phẩm dùng chung, độc lập công cụ, dành cho các nhóm làm docs-as-code.

All examples use a **fictional super-app called "NovaApp"** with generic mini-apps (Payments, Booking, Wallet, Rewards). The patterns are industry-generic super-app patterns (publicly known from Grab/Gojek/WeChat-style ecosystems) and contain no proprietary information.

---

## The tree (one-line role per folder)

```
product-docs/
├── 00-discovery/        # Why are we building this? Raw business needs + research.
│   ├── brd/             # Business Requirements Documents (the "what & why" from the business).
│   └── research/        # User/market research feeding discovery.
├── 01-product/          # What product are we building? Brief, PRD, roadmap.
│   ├── product-brief/   # One-page product framing before a full PRD.
│   ├── prd/             # Product Requirements Documents (the product spec).
│   └── roadmap/         # Time-phased view of what ships when.
├── 02-requirements/     # Precise requirements derived from the PRD.
│   ├── functional/      # Functional Requirements (behavior the system must exhibit).
│   └── non-functional/  # Non-Functional Requirements (performance, security, etc.).
├── 03-design/           # How will we build it? Architecture, decisions, UX.
│   ├── architecture/    # System/solution architecture documents.
│   ├── adr/             # Architecture Decision Records.
│   └── ux/              # UX flows, wireframes, interaction specs.
├── 04-delivery/         # How is work broken down and verified?
│   ├── epics/           # Large bodies of work grouping related stories.
│   ├── stories/         # User stories — the unit of delivery.
│   └── test-plans/      # Test plans and cases validating requirements.
└── traceability/        # The end-to-end matrix linking every layer together.
```

---

## Traceability chain

The core idea: every artifact links **upstream** (where it came from) and **downstream** (what it feeds). Design (architecture + ADRs) informs delivery rather than sitting in the linear flow.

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

**Linear chain:** `BRD → PRD → FR / NFR → Epic → User Story → Test`
**Cross-cutting:** Design (`architecture` + `adr`) and `ux` inform delivery; `research` feeds discovery.

---

## How to use

1. **Copy** this `product-docs/` folder into your repository's `docs/` directory (e.g. `docs/product-docs/`).
2. **Delete** the layers or sub-folders you do not need — the structure degrades gracefully.
3. **Start at `00-discovery/`**: capture business needs in a BRD, then move rightward through the numbered folders as your idea matures.
4. **Copy a `_TEMPLATE-*.md`** in the relevant folder, rename it per that folder's naming convention, and fill in the blanks.
5. **Maintain `traceability/`** as the single map linking BRD → PRD → FR/NFR → Epic → Story → Test.

Each folder contains its own `README.md` describing its role, what goes in it, naming convention, traceability links, template, and owning role.

---

## Numbering rationale

The `00 → 04` prefixes encode the **SDLC flow** so the folders sort in lifecycle order on disk and in any file tree:

| Prefix | Stage | Question answered |
|--------|-------|-------------------|
| `00`   | Discovery     | Why are we building this? |
| `01`   | Product       | What product solves it? |
| `02`   | Requirements  | What exactly must it do? |
| `03`   | Design        | How will we build it? |
| `04`   | Delivery      | How is it built and verified? |
| `traceability/` | Cross-cutting | How does everything link end to end? |

Numbering is reserved up to `05` so teams can insert an additional stage (e.g. `05-operations/`) without renumbering existing folders.
