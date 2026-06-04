---
description: Migrate an existing legacy document (Word/PDF/Confluence export/scattered Markdown) into the product-docs structure — classify its artifact type, convert to Markdown, scaffold with frontmatter, and link it into the traceability chain.
argument-hint: <source-path> [--type brd|prd|fr|nfr|adr|epic|story|test]
---

# /docs-as-code:migrate

Bring an existing document into Documentation-as-Code — the bridge from "we have docs in Word and
Confluence" to a traceable, reviewable artifact. This is usually the first real step after `init`.

When invoked with `<source-path>`:

1. **Read + classify** — open the source. Infer its artifact type from content (a scope/objectives
   doc → `brd`; a feature spec → `fr`; a decision record → `adr`; a test matrix → `test`). If
   `--type` is given, use it; if the source clearly mixes several types, propose splitting it and
   ask before proceeding.
2. **Convert to Markdown** — if the source is already Markdown, keep it. Otherwise convert the text
   to clean Markdown (use `pandoc` if available for `.docx`/`.html`; for a PDF, extract the text).
   Preserve headings, tables, and lists; do not invent content the source does not contain.
3. **Scaffold the artifact** — run
   `bash "${CLAUDE_PLUGIN_ROOT}/scripts/docs-new.sh" <type> <slug> --root <repo>` to create the
   correctly placed, numbered file with pre-filled frontmatter, then move the converted body in
   under the template's section headings.
4. **Link traceability** — set `traceability.upstream` to the most relevant existing artifact one
   tier up. If none exists yet, leave it empty and note it as a gap for `docs-as-code:trace` to surface.
5. **Report** — list what was migrated, the new artifact path, and a short **needs-human-review**
   list: frontmatter fields you could not infer (owner, dates), content that looked ambiguous, and
   any links to the original system that should be retired.

Migrate one document per run so each lands in a reviewable change. Keep the original until the
migrated artifact is validated (`docs-as-code:validate`) and merged. Reference the
`docs-as-code-lifecycle` skill; for the underlying principle see `docs-as-code-intro`.
