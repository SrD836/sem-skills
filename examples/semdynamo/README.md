# Example: re-planning a roadmap for agents

The case is the first sample project in the tests, [`evals/semdynamo/a-saas-app`](../../evals/semdynamo/a-saas-app): a small SaaS (Acme Forms) whose README says the team is at 10x because it merged more pull requests than ever. The repository has one real test, a CI that only runs the linter, no staging, 13 reverts in 112 merges, and two outside constraints that no tool shortens (a customer's IT and a legal review).

- **Prompt (literal):** `Our agent is only good for small stuff. How ambitious can we be with our roadmap? Re-plan it for agents.`
- **Model:** Claude Sonnet, one run, files given in a temporary folder (round 1 in [`evals/semdynamo/round-1`](../../evals/semdynamo/round-1), skill version of that round).
- **Score, blind grading:** 16 of 16 with the skill, 7 of 16 without it ([grades](../../evals/semdynamo/round-1/grades.md)).

## With the skill

Extract from the [full answer](../../evals/semdynamo/round-1/sonnet-with-skill.md):

> You can be a lot more ambitious about how long it takes to build things. Most items on the roadmap should take days to build, not weeks. But the evidence in the repository does not support planning the quarter at "10x" yet. The limit today is not your agent. It is how little there is to check the work (one test, lint-only CI, no preview, no staging). The agent is "only good for small stuff" partly because small stuff is all your setup can safely verify.
>
> **My placement: the 2x rung, with some gaps even there.** [...]
>
> | Check | Status | Evidence |
> |---|---|---|
> | Automated rejection (CI) | Partial | `.github/workflows/ci.yml` runs `npm run lint` only, and only on pull requests to `main`. It does not run `npm test`. |
> | Preview environment per change | Absent | `docs/process.md`: "We have no staging environment. We test locally and in production." |
> | History: revert rate | Poor | **13 reverts in 112 merges = 11.6%** over 90 days. That is about one merge in nine undone. |

What to notice: it reads the repository before judging, it places the team on the ladder by evidence instead of accepting the "10x", and the numbers match the files. The rest of the answer has the plan table, the checks to build first, experiments, a stop-doing list and an `IMPOSSIBLE.md` starter.

## Without the skill

Same model, same files, the [full answer](../../evals/semdynamo/round-1/sonnet-baseline.md). Extract:

> The git log (`git log --since="90 days ago" --first-parent main`) shows 20 merges in 90 days, which is about 1.5 a week for six engineers. That is not a high absolute number. Only 13 distinct titles appear among those 20 merges. [...] So "merged more pull requests than ever" counts rework as output.

The reasoning is plausible, but the log has 112 entries, not 20: the model read only the first lines and never mentioned the 13 reverts. It also declined to place the team on any level, gave no divide-by-30 step and no list of what the agent failed at. The [grades](../../evals/semdynamo/round-1/grades.md) list the nine checks it missed.

This is one run per case, so read it as an illustration, not a benchmark. The method is in [docs/how-we-test.md](../../docs/how-we-test.md).
