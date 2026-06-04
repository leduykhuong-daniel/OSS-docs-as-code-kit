# CI examples — target-repo-ready

Copy-paste snippets that run the docs gate in a repo that has adopted the kit. They assume the
kit's `scripts/` are available on the runner (vendored into the repo, installed as the plugin, or
fetched in a setup step) and that the repo's docs live under `docs/`.

## GitHub Actions

`.github/workflows/docs-validate.yml`:

```yaml
name: docs-validate
on:
  pull_request:
  push:
    branches: [main]
jobs:
  docs-validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.x"
      - name: Validate docs frontmatter + lint + links
        run: bash scripts/docs-validate.sh docs
      - name: Verify traceability has no dead links
        run: bash scripts/docs-trace.sh docs --check
      - name: Verify contracts have required frontmatter
        run: bash scripts/check-contracts.sh
```

Mark the `docs-validate` job as a **required status check** in branch protection (Settings →
Branches) so a red gate blocks merge.

## GitLab CI

`.gitlab-ci.yml`:

```yaml
docs-validate:
  stage: test
  image: python:3-slim
  script:
    - bash scripts/docs-validate.sh docs
    - bash scripts/docs-trace.sh docs --check
    - bash scripts/check-contracts.sh
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == "main"
```

A non-zero exit from any script fails the pipeline; set the job as required for merge requests.

## Generic / any CI

The rule is identical everywhere — run the one script and let its exit code gate the merge:

```bash
bash scripts/docs-validate.sh docs   # exit non-zero on any frontmatter/lint/link failure
```

Optionally add `docs-trace.sh docs --check` (traceability) and `check-contracts.sh` (contracts) as
additional required steps.

## Where the scripts come from

- **Vendored** — copy the kit's `scripts/` into the repo (simplest; pin a version).
- **Plugin** — if the team uses Claude Code, the scripts live under `${CLAUDE_PLUGIN_ROOT}/scripts/`;
  a thin wrapper script in the repo can `exec` them.
- **Fetched** — a setup step that `git clone`s the kit at a tag and adds `scripts/` to `PATH`.
