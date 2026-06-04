---
description: Render the traceability chains as a Mermaid flowchart from product-docs frontmatter — a visual BRD→PRD→FR/NFR→Epic→Story→Test graph, with missing-but-referenced artifacts flagged. Drops straight into a Markdown doc or a docs site.
argument-hint: [path] [--write <file>]
---

# /docs-as-code:diagram

Turn the traceability matrix into a picture — the same `upstream`/`downstream` frontmatter that
`docs-as-code:trace` reads, rendered as a Mermaid graph you can paste into any Markdown doc.

When invoked:

1. **Generate** — run `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-diagram.sh" <path>` to emit a
   `flowchart TD` where every edge is parent → child across the chain. Each node shows the artifact
   id and its `status`; an id that is referenced but has no file is flagged `MISSING` in red.
2. **Place it** — print the Mermaid block, or pass `--write traceability/TRACE-diagram.md` to save
   it next to the matrix so it renders on GitHub/GitLab and in a docs site.
3. **Read it** — a node with no incoming edge is a root (a BRD); a requirement with no path to a
   `TEST-*` node is an unverified requirement; a `MISSING` node is a dead link. Pair with
   `docs-as-code:trace --check` for the exact list.

Keep the diagram generated, never hand-drawn — a hand-maintained graph drifts the moment a link
changes. Reference the `docs-as-code-lifecycle` skill.
