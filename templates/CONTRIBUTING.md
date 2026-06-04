<!--
  Product-docs CONTRIBUTING skeleton — copied into a target repo's root by `docs-as-code:init`.
  This describes how to contribute to THIS repo's documentation (not to the docs-as-code kit).
  Replace <placeholders> and delete this comment after copying.
-->
# Contributing to the docs

This repository treats documentation as code: docs live in Markdown under `docs/product-docs/`,
change through pull requests, and are checked in CI — the same gate as source code.

## The golden rule

**Docs, the code they describe, and any affected contract change together — in one pull request.**
A behaviour change with no doc update (or a doc update with no review) is how drift starts.

## How to add or change a doc

1. **Create the artifact** — `/docs-as-code:new <type> <slug>` (or copy the matching template from
   `docs/product-docs/`). Types: `brd`, `prd`, `fr`, `nfr`, `adr`, `epic`, `story`, `test`.
2. **Fill the frontmatter** — `title`, `status`, `owner`, and the `traceability` block are required.
   See the frontmatter rules your `docs-as-code:validate` step enforces.
3. **Link upstream** — point `traceability.upstream` at the artifact one tier up (a new FR links to
   its PRD), so the BRD → PRD → FR/NFR → Epic → Story → Test chain stays whole.
4. **Validate locally** — run `/docs-as-code:validate` (or the project's docs CI script) before you
   open the PR; fix every `file:line` it reports.
5. **Open the PR** — `/docs-as-code:review` checks the "changed together" rule, assigns reviewers
   from `CODEOWNERS`, and drafts the PR description (what / why / who is impacted / breaking? / migration).

## Reviews & ownership

- Reviewers come from **`CODEOWNERS`** plus the `owner` frontmatter field.
- For an **API contract** change, the contract's `consumers` are required reviewers — they confirm
  "we know, and we will migrate." Adding a **required** field is always a breaking (major) change.

## Status lifecycle

Promote an artifact with `/docs-as-code:promote`: `draft → review → active → deprecated`.
Do not mark something `active`/`published` until its traceability chain has a downstream Test —
promoting an unverified requirement is flagged on purpose.

## Before you push

- [ ] Docs + code + (contract) are in the same PR.
- [ ] `docs-as-code:validate` passes (frontmatter + lint + links).
- [ ] Traceability links resolve; no orphaned or unverified artifact introduced.
- [ ] Breaking contract change → consumers assigned + migration deadline set.

Questions about ownership or where a doc belongs → ask in <#your-docs-channel> or open an issue.
