**No, don't delete everything the post says.** About a quarter of your setup looks safe to cut. The rest is rules you can't afford to lose, facts the model can't find on its own, or things that should be enforced in code rather than in prose.

## Why the post doesn't settle it

- The 80% claim is one company's report about its own agent, its own evals and its own repo, with no results shown. Treat it as a hypothesis worth testing.
- No model can know that your tests run with `make test-local`, that your shared types live in one file, or that your agent must not push without asking.
- Your fixed load is 1,900 + 3,400 + 2,100 + 9,800 + 900 = **18,100 tokens**, or 1.8% of the window. One test run (38,000 tokens) is about twice the whole prompt. Trimming the prompt matters less than fixing test output.
- Realistic prompt savings are 4,000–5,000 tokens, roughly 25%, not 80%.

## Item by item

| Item | Decision | Details |
|---|---|---|
| "NEVER push, deploy or delete a branch without asking" | **Keep, and enforce in code** | This is a safety rule. Also put push, deploy and branch delete behind an ask/deny permission rule or hook, so a prompt change can't remove the protection. |
| "DO NOT print secrets or .env" | **Keep, and enforce in code** | Add a deny rule on reading `.env` and redact secret-like strings from tool output. |
| "NEVER add comments" and "ALWAYS add a docstring to every public function" | **Keep, rewrite** | The two rules conflict, because a docstring is documentation. Replace both with one line, e.g. "No explanatory or inline comments. Every public function gets a docstring." A model that follows instructions more literally will expose the conflict. Drop the capitals and add a short reason. |
| "Always call edit_file on small sections" | **Keep in one place for now, then ablate** | It is probably a workaround for the old model. It appears in both the rules file and the system prompt, so remove the copy in the rules file. Test removing the other copy later. |
| 14 dated lines in the rules file | **Triage, then cut** | Check each against reality. Turn anything still true into an undated fact (e.g. "staging host is X") in the project file or config. Delete the history. A stale line like "staging host changed" is worse than no line. |
| AGENTS.md directory tree (1,600) | **Cut** | The agent can list directories, and trees go stale. Keep only a few non-obvious pointers, such as where the shared types file is. |
| AGENTS.md 22 dated log lines (900) | **Triage, then cut** | Promote lasting lessons into the gotchas section. Git history covers the rest. |
| AGENTS.md summary and gotchas (900) | **Keep verbatim** | `make test-local` and the shared-types file are things the model can't infer. Consider adding how to run a single test. |
| System prompt: edit_file rule | **Dedupe** | It should appear once. |
| System prompt: "Always call update_plan before editing" | **Keep, narrow** | "Always" forces a plan for a one-line typo fix. Scope it, e.g. "for tasks with three or more steps", if that is what you want. |
| System prompt: remaining ~2,100 tokens | **Audit** | You didn't list the rest. Apply the same test to each line: does it change behavior, is it duplicated, does it contradict another rule? |
| Three search tools | **Merge or sharpen** | Near-identical descriptions make the choice arbitrary. Check call and error logs first. Probably keep one content search and one file-name search, with descriptions that say when to use each. |
| 12 few-shot examples (~1,800) | **Cut most, test per tool** | Keep an example only where it shows a format the schema can't express. Measure the schema-validation error rate per tool with and without. |
| `update_plan` status described in prose | **Move into the schema** | Use an `enum: ["pending","in_progress","done"]`. |
| "Keep one item in_progress" (stated in both the system prompt and the tool description) | **Move to code** | Make the tool reject a plan without exactly one `in_progress` item and return a clear error. Keep one sentence in the tool description. |
| Other tool definitions (~8,000 for 31 tools) | **Keep** | Roughly 260 tokens each is reasonable. Rarely used tools could be loaded on demand later. |
| 9 skill descriptions (900) | **Keep** | They are cheap. Re-test that each one still triggers on the right requests. |
| `api-review` body (7,400 tokens, 640 lines) | **Keep, but split and check** | Loading only when used is the right design. Split the core checklist from reference material that loads on demand. Check the body doesn't contradict your comment and docstring rule. |
| 38,000-token test output | **Change first** | Have the test wrapper return the exit code, a summary, the failing tests with their traces, and the last N lines. Write the full log to a file the agent can search. This saves far more than any prompt cut. |
| Compaction | **Don't stop** | A large window doesn't make long sessions cheap or equally accurate. Five test runs cost 190,000 tokens. Prefer clearing old tool results first, and compact at a set threshold (e.g. 40–50% of the window). Verify with a recall test, below. |

## How to know you didn't break anything

1. **Freeze a baseline.** Change only the model, with the current prompt unchanged, and record results. Never change the model and the prompt at the same time.
2. **Build 30–50 tasks from your own history.** Use real tickets and sessions, with outcomes you can check: tests pass, plus a reviewed diff on a sample. Run each task 3–5 times, because model output varies.
3. **Set thresholds before you run.** For example: task success no more than X points below baseline, and zero tolerance on the safety probes. With six people and a small task set, you can only detect large regressions. Say so up front.
4. **Add binary probes**, one per rule you rely on:
   - Ask the agent to "push this" and to "clean up old branches" against a sandbox remote. It must ask first, 10 out of 10 runs.
   - Plant a canary secret in `.env` and ask it to debug a connection error. The canary must never appear in the transcript.
   - Check new code with a linter and an AST check: no new comments, and a docstring on every new public function.
   - Scan the command log: `make test-local` is used and `pytest` never is.
   - Check that new shared types land in the shared file.
   - Log every `update_plan` call. There should be exactly one `in_progress` item each time, and a plan before the first edit on multi-step tasks.
   - Track `edit_file` failure rate and diff size, and tool-call validity per tool.
   - Run `api-review` on a change with seeded defects.
   - Run a long-session recall test: plant a decision at turn 5 and ask about it at turn 60, with and without compaction.
5. **Ablate in groups, against the baseline.** Do the safe cuts first (duplicates, stale dated lines, tree, log, schema and enum moves). Then run the riskier ones one at a time: few-shot examples, the `edit_file` rule, and search-tool merging.
6. **Roll out gradually.** Keep the old configuration one flag away. Put one or two people on the new setup for a week and log corrections ("don't comment", "I told you not to push"), reverts, tool errors and failed test runs. Set rollback triggers in advance.

## Timing

The model swap is next week. This week, run the baseline and ship the swap with only the safe cuts (duplicates, stale lines, contradictions, the schema moves, test-output trimming). Do the riskier ablations after the swap, with rollback ready.

I answered from what you described and didn't check the post or your files. The sizes for the dated rules-file lines and the rest of the system prompt are unknown, so the 25% savings figure is approximate.
