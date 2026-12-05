# Checks and signals

Where to look, how to count, and templates. Adjust to the project's language and tools; these are starting points, not a complete list.

## Where checks usually live

| Check | Look for |
|---|---|
| CI on every branch | `.github/workflows/`, `.gitlab-ci.yml`, `.circleci/config.yml`, `azure-pipelines.yml`, `Jenkinsfile`, `bitbucket-pipelines.yml` |
| Unit and integration tests | `tests/`, `test/`, `__tests__/`, `spec/`, `*_test.go`, `*.test.ts`, `*.spec.js`, `test_*.py`; the `test` script in `package.json`, `Makefile`, `pytest.ini`, `pom.xml`, `Cargo.toml` |
| Type checks and linters | `tsconfig.json`, `mypy.ini`, `pyproject.toml` (ruff, mypy), `.eslintrc*`, `biome.json`, `golangci.yml` |
| Evals for model-backed features | `evals/`, `promptfoo*.yaml`, `*.eval.*`, golden files, snapshot folders |
| Visual regression | `playwright.config.*`, `chromatic`, `percy`, `backstop.json`, `__snapshots__/` |
| Performance budgets | `lighthouserc.*`, `bundlesize` or `size-limit` config, benchmark folders |
| Contract tests | `pact`, OpenAPI files with validators, schema tests |
| Preview environments | `vercel.json`, `netlify.toml`, `wrangler.toml` (previews), `docker-compose*.yml`, review-app config in the CI files |
| Feature flags and rollouts | strings like `featureFlag`, `isEnabled(`, `LaunchDarkly`, `Unleash`, `GrowthBook`, `flagsmith`, `canary`, `rollout` |
| Telemetry | `sentry`, `datadog`, `opentelemetry`, `posthog`, `plausible`, dashboards linked in the README |
| Written definition of good | `docs/specs/`, `docs/adr/`, `RFC*`, issue templates with acceptance criteria, `CONTRIBUTING.md` |

Report each finding with the file path. If a check exists but is not wired into CI, say so; a test nobody runs is a partial check.

## Revert rate from git history

Revert rate = the share of merged changes that were later undone or fixed with an immediate rollback. Count it over a fixed window (for example 90 days) and compare it before and after the team raised its target.

```bash
# merged changes in the last 90 days (adjust the branch name)
git log --since="90 days ago" --first-parent --oneline main | wc -l

# reverts in the same window
git log --since="90 days ago" --first-parent --oneline -i --grep="^revert" main | wc -l

# quick look at commit subjects that smell like rollbacks or hotfixes
git log --since="90 days ago" --first-parent --oneline -i --grep="revert\|rollback\|hotfix\|undo" main
```

Divide the second number by the first. Caveats to state with the number: squash merges can hide reverts inside other commits, some teams roll back with a flag instead of a commit, and a small sample (under about 30 merges) says very little. If git history is not available, ask the user for the number of rollbacks and releases over a period.

DORA's "change fail rate" (deployments that need an immediate rollback or hotfix) and "deployment rework rate" (unplanned deployments caused by a production incident) measure close relatives of this. They are a good place to start if the team already tracks them. DORA gives no threshold, so compare a team with its own earlier numbers.

## IMPOSSIBLE.md template

```markdown
# IMPOSSIBLE.md

What our agent tried and could not do. Re-run each entry when a new model arrives, with a better input and a better check.

## <short name of the task>
- Date and model: <date, model name and version>
- Task and prompt: <what was asked, verbatim or linked>
- Context given: <files, docs, tools>
- Check that failed: <the test, review or metric, and what it showed>
- Suspected cause: <vague goal | missing check | model limit | not sure>
- Next try: <what to change, and when>
```

## Experiment card

```markdown
## <decision being debated>
- Cheapest test: <prototype and dogfood | five-user round | fake door | small cohort | A/B>
- Metric and threshold: <for example: 15% of requesters use it weekly after 30 days>
- Written down on: <date, before launch>
- Kill date: <date>. Default if the threshold is missed: remove it.
- Blast radius: <who sees it, how it is labelled, how to switch it off>
```

## A prompt you can give an agent once the checks exist

```text
Goal: <the bigger goal, in one sentence>.
Guardrails: <what must never change: public API, data, prices, security rules>.
Definition of done: <the commands or checks that must pass, and the evidence you must show>.
Do not script the steps. If you cannot meet the definition of done, stop and tell me what is missing.
```
