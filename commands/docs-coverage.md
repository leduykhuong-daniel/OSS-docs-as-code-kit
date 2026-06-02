---
description: Measure documentation health — coverage (% features documented), freshness (recency), contribution rate (distinct authors), and contract-sync (% contracts matching code). Prints a compact dashboard.
---

# /docs-coverage

Report the four docs-health metrics so a team can see a neglected area before it rots
(Lesson 5 metrics + Lesson 6 contract-sync).

When invoked:

1. **Coverage** — docs with valid frontmatter ÷ tracked features.
2. **Freshness** — distribution of last-updated dates; count docs older than 6 months.
3. **Contribution** — distinct doc authors in the last period (a bus-factor signal).
4. **Contract-sync** — % of contracts passing the provider↔contract check. This is the one
   metric that *must* be automated — it is the early warning for a "Minh incident".
5. Print a compact dashboard and call out the single metric trending worst.

Keep it cheap — just enough to spot a neglected area, not a heavy analytics rig. Defer the
measurement to `scripts/docs-coverage.sh` (P2). Reference the `docs-as-code-lifecycle` skill.
