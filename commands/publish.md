---
description: Set up or build a static documentation site from the product-docs Markdown — wires a site generator (VitePress or MkDocs), a navigation tree from the docs structure, search, and a build step suitable for CI/Pages deploy. Docs become a browsable site without leaving Markdown.
argument-hint: [--generator vitepress|mkdocs] [--build]
---

# /docs-as-code:publish

Make the docs browsable — a searchable static site built from the same Markdown that lives in git,
so there is no second source of truth and the site is regenerated on every merge.

When invoked:

1. **Pick the generator** — default to **VitePress** (Markdown + Vue, fast, good search) for a
   JS-stack repo, or **MkDocs (Material)** for a Python-stack repo. Honor `--generator` if given.
2. **Scaffold config** — create the minimal generator config at the repo root pointing its docs
   root at `docs/`. Generate the **navigation** from the product-docs structure (00-discovery →
   04-delivery + contracts + traceability) so the site mirrors the architecture, and enable search.
3. **Surface traceability** — include the `traceability/TRACE-matrix.md` and, if present, the Mermaid
   diagram from `docs-as-code:diagram` so the chain is visible in the site.
4. **Build** — with `--build`, run the generator's build (`vitepress build docs` or `mkdocs build`)
   and report the output directory; otherwise just scaffold and print the build + deploy commands.
5. **Deploy hint** — suggest one deploy path (GitHub Pages / GitLab Pages / Cloudflare Pages) wired
   to run the build on merge to `main`, so the published site never lags the repo.

Do not duplicate doc content into the site config — the site is a *view* of `docs/`, generated, never
hand-curated. Reference the `docs-as-code-lifecycle` skill; for CI/deploy wiring see the
`docs-as-code-ci-setup` skill.
