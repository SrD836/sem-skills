# semlethe evals

Three plain-text scenarios, 14 yes/no checks (`criteria.md`), a trigger set (`trigger_eval.json`, 12 queries that should trigger the skill and 12 that should not) and the steps to repeat them (`run.md`).

| File | What it tests |
|---|---|
| `a-support-agent.md` | Audit of a pasted memory: contradicting refund rules settled by a transcript line, an oversized index, per-ticket files, a live-looking key, state lines |
| `b-diligence-team.md` | Design for four agents, 60 contracts, untrusted emails, personal data, no decision on transcripts |
| `c-wiki-decision.md` | Go or no-go on a wiki built by dreaming over 40,000 documents, using the pilot's numbers |

`round-N/` holds the raw answers and `grades.md` of each blind-graded round. `superseded/` holds two earlier rounds that are not valid: in them the plugin shipped a slash command with the same name as the skill, and Claude Code loads the command in that case, so the "with skill" runs did not measure the skill. They are kept for transparency and are not used in any claim.

The runs can read the skill but cannot execute its scripts (`run_eval.py` allows only the Skill and Read tools), so they measure the method, not the scripts. The scripts are covered by `plugins/semlethe/skills/semlethe/scripts/test_semlethe.py`.

## Trigger test (5 December 2026)

Three new realistic requests (2 that should trigger the skill, 1 close one that should not), run with Claude Haiku, one run each, with all the plugins of the repository loaded at once, before and after rewriting the description. Results, queries and the exact method are in [`trigger_results.json`](trigger_results.json). Fired means the Skill tool was called with this skill's name.

| | Should trigger | Fired | Should not | Fired |
|---|---|---|---|---|
| Before (description published at commit 7b7b271) | 2 | 1 | 1 | 0 |
| After (description of this version) | 2 | 2 | 1 | 0 |

One sample per query, so this is a sanity check and not a rate. A wording tried earlier the same day fired 2 of 2; Haiku's single answers vary from run to run. The 12 + 12 queries of `trigger_eval.json` were not run.
