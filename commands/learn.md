---
description: Introduce and teach Documentation-as-Code to the user — explain the principle, walk the curriculum, and guide them to apply it to their own repo. Use when someone is new to docs-as-code or wants a guided introduction.
---

# /docs-as-code:learn

Guide the user through Documentation-as-Code, adapting to how much they already know. Teach,
don't dump — one concept at a time, check understanding, use the worked example.

When invoked:

1. **Gauge** — ask one question: brand new, or after a specific topic (Markdown authoring,
   traceability, contracts, CI, super-app strategy)?
2. **Core idea** — treat docs like code: plain text (Markdown), versioned in Git, reviewed via
   pull request, checked by CI. Make it concrete with the **"Minh incident"** of Lesson 1: a
   refund API gained a required field, the wiki was never updated, and production broke over a
   weekend. Docs-as-code turns that into a red CI check *before* merge.
3. **Walk the curriculum** — point to [`docs/lessons/`](../docs/lessons/) (Track A, in order);
   summarize each lesson in a sentence; use [`examples/nova-superapp/`](../examples/nova-superapp/)
   as the living, end-to-end worked example.
4. **Apply** — offer to bootstrap their repo with `/docs-as-code:init`, then start the first
   chain with `/docs-as-code:new brd <slug>`.

Draw on the `docs-as-code-intro` skill for the canonical framing and `docs-as-code-lifecycle`
for the full toolset.
