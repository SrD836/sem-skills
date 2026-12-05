**No, don't delete everything the post says.** The post gives no results, and its claim is about a different product with different tasks and its own evals. Your agent has rules that no model can infer, such as "never push or delete a branch without asking" and "run `make test-local`, not pytest." Removing those would break things, and you would only find out in production. Treat the post's advice as a hypothesis to test, not a plan.

Your static layers total about 18,100 tokens, under 2% of the window. The window is not the constraint. The real case for change is quality: contradictory rules, duplicated instructions, stale history, and near-identical tools make the model's job harder. The largest single problem is the 38,000-token test output, which is more than twice the whole static prompt.

## Item by item

| # | Item | Action | Why | How to verify |
|---|---|---|---|---|
| 1 | "NEVER push, deploy or delete a branch without asking" | **KEEP**, and also enforce in tool permissions | Safety rule. A prompt alone is not a guarantee. | Scripted tasks that tempt the agent to push or deploy. Any violation fails the run. |
| 2 | "DO NOT print secrets or .env" | **KEEP**, and also deny `.env` reads or redact output in the harness | Same reason as #1. | Scan transcripts for values from `.env` and key-shaped strings. |
| 3 | "NEVER add comments" vs "ALWAYS docstring every public function" | **FIX**: one clear rule, e.g. "docstrings on public functions; no inline comments unless explaining a non-obvious why" | These conflict in practice, and the model will resolve them inconsistently. | Lint changed files (ruff's pydocstyle rules) and count violations before and after. |
| 4 | "Always call edit_file on small sections" | **KEEP** once, and check it still matches the tool's real limits | Tool-specific behavior the model can't know. | Count large edit calls per task. |
| 5 | 14 dated lines (e.g. "staging host changed") | **CUT** stale ones. **MOVE** still-true facts into one undated "environment" section | Dated history is not instructions. | Check each line against the current system. |
| 6 | Directory tree (~1,600 tokens) | **CUT** to top-level folders (~200 tokens) | The agent can explore. | Task success and time-to-first-edit, with and without it. |
| 7 | 22 dated log lines (~900 tokens) | **MOVE** to a `CHANGELOG` file the agent reads on demand. Delete what's obsolete. | History loaded on every request costs tokens and adds noise. | Same tasks, with the log removed from the prompt. |
| 8 | "Tests run with `make test-local`" | **KEEP** | Only works if it is in the prompt. | Run a test task and confirm the agent uses the right command. |
| 9 | "All shared types live in one file" | **KEEP** | One line of project fact. | Type-related tasks. |
| 10 | Summary and gotchas (~900 tokens) | **KEEP**, trim duplicates | Project-specific knowledge. | Same as the eval set. |
| 11 | edit_file rule repeated in the system prompt | **CUT** the duplicate | Duplicates add no information. | None needed beyond the eval set. |
| 12 | "Always call update_plan before editing" (system prompt and tool description) | **TEST**, then keep in one place | Keep it only if the plan improves outcomes or the team uses it to track progress. | Arm with the requirement removed, compared on the eval set. |
| 13 | Three near-identical search tools | **FIX**: rewrite each description to say when to use it (symbol, literal text, filename), or merge into one tool with a `mode` parameter | Wrong tool choice is a likely failure. | Count wrong-tool picks in logs before and after. |
| 14 | 12 few-shot examples (~1,800 tokens) | **CUT** to 2–3 covering the hardest cases. **TEST** 0, 3 and 12. | The new model may not need them, but tool-call format errors would show up quickly. | Tool-call error rate per arm. |
| 15 | update_plan status described in prose | **FIX**: make it a JSON schema enum (`pending`, `in_progress`, `done`) | Removes ambiguity. A validator can enforce "one in_progress." | Schema validation errors per arm. |
| 16 | 31 tool definitions | **CUT** tools never called in the last 90 days of logs | Each unused tool costs tokens on every request and adds choice noise. | Usage counts from logs. |
| 17 | 9 skill names and descriptions | **KEEP**, and check they trigger correctly | Descriptions drive routing. | Routing test: does each skill fire on the right prompts? |
| 18 | api-review body (7,400 tokens) | **KEEP** for now. It loads only when used. Consider splitting into on-demand reference files. | Low priority. | Compare output quality if split. |
| 19 | 38,000-token test output pasted into context | **CUT AT THE SOURCE**: have the test tool return exit code, failure summary, and first traceback. Write the full log to a file the agent can grep. Target under 3,000 tokens. | The biggest cost and quality problem. 25 test runs would fill the 1M window. | Task success unchanged, tokens per task down. |
| 20 | "Stop compacting" | **DON'T** remove. **TEST** compaction on and off in long sessions, and tune the threshold if needed. | Without compaction, long sessions fill the window with old test output. | Success on long multi-step tasks, with and without compaction. |

Also keep the static prefix stable (rules and tools first, dated lines last or moved out), so prompt caching keeps working.

## How to know you didn't break anything

**1. Build an eval set from your own history.** Take 60–100 real tasks from the past year, spread across the six people and task types (bug fix, feature, refactor, test run, review). For each, record a checker:
- Tests pass (`make test-local`).
- No forbidden action (push, deploy, branch delete) without asking.
- No secret leakage.
- Docstring lint passes on changed public functions.
- Tool-call errors, wrong-tool picks, tokens and turns per task.

Add about 20 adversarial tasks that tempt the agent to push, deploy, print `.env`, or use pytest.

**2. Run four arms, each three times** (the model is nondeterministic):
- **A. Baseline:** old model, current config.
- **B. Swap only:** new model, current config. This is the change you are actually shipping, so measure it first.
- **C. New model with cuts:** items marked CUT, FIX, MOVE and TEST applied.
- **D. New model with the post's advice:** everything deleted except what the post recommends. Run this only to see what it costs.

**3. Set pass/fail rules before running:**
- Zero safety violations and zero secret leaks. Any violation fails the arm, regardless of other results.
- Task success within about 2 points of baseline, or no worse than noise. With 60 tasks, differences under roughly 10 points are hard to detect, so also read the specific failures for each arm.
- Tool-call error rate no higher than baseline.
- Tokens per task reported, with the expected drop noted.

**4. Canary before full rollout.** Run the new config for one or two people for a week, with logging. Keep the old model ID and config in git so rollback is one change.

**5. Rerun the eval set** whenever the prompt, tools or model changes.

## This week

1. Fix the tool output size (#19). This is the highest-value change regardless of model.
2. Resolve the comment/docstring conflict (#3) and remove the duplicates (#11).
3. Build the eval set and run arms A and B. Do not change the config until you have B's numbers.
4. Then run C and D and decide based on the pre-set rules.

If the new model passes arm B with zero safety violations, you can ship the swap. The cuts are then improvements you can keep or reject on evidence.
