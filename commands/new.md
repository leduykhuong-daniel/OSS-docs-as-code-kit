---
description: Create a new product-docs artifact (brd|prd|fr|nfr|adr|epic|story|test) from the matching template, with frontmatter pre-filled and traceability auto-linked to its upstream artifact.
argument-hint: <type> <slug>
---

# /docs-as-code:new

Create one new product-docs artifact, correctly placed, named, and linked.

When invoked with `<type> <slug>`:

1. Resolve `<type>` → template + folder under `${CLAUDE_PLUGIN_ROOT}/templates/product-docs/`:
   `brd`→`00-discovery/brd`, `prd`→`01-product/prd`, `fr`→`02-requirements/functional`,
   `nfr`→`02-requirements/non-functional`, `adr`→`03-design/adr`,
   `epic`→`04-delivery/epics`, `story`→`04-delivery/stories`, `test`→`04-delivery/test-plans`.
2. Copy the matching `_TEMPLATE-*.md` to the target folder, named `<TYPE>-NNN-<slug>.md`
   (next free number in that folder).
3. Pre-fill frontmatter: `id`, `title`, `status: draft`, `owner`, `date`.
4. Auto-link `traceability.upstream` to the most recent artifact one tier up
   (e.g. a new FR links to the latest PRD). Ask the user if the upstream is ambiguous.
5. Open the file and tell the user which fields to fill next.

Keep it minimal; do not invent content the author must own. Numbering and upstream auto-linking
are handled by `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-new.sh" <type> <slug>`.
Reference the `docs-as-code-lifecycle` skill.
