# Migration plan: what to keep, cut, move and test

**No, don't delete everything the post says.** The post is an unsupported claim. The "80% removed with no measurable loss" refers to that company's own agent and evaluations, and it shows no numbers. Your setup holds three different kinds of content, and only one kind is what the post is about:

- **Facts, policies and preferences**: `make test-local`, types in one file, ask before push, no secrets. No model can infer these, however capable. **Keep.**
- **Workarounds for the old model**: "edit small sections", few-shot examples, repeated reminders, the directory tree. These are the real candidates. **Cut, but only after testing.**
- **Stale content**: dated log lines, dead facts. **Delete or move**, whatever the model.

## Where the tokens are

The fixed load is 18,100 tokens, which is 1.8% of the window. Trimming it saves cost and removes conflicts, but it won't free meaningful space. One test run (38,000 tokens) is more than twice the whole fixed prefix. Ten runs fill 38% of the window. So the test output is the biggest item, and compaction is not something to drop.

Re-measure all sizes with the new model's tokenizer. Your estimates may shift.

## Item by item

| Item | Action | Why and how |
|---|---|---|
| **"NEVER add comments"** vs **"ALWAYS document every public function with a docstring"** | **Fix** | These conflict, because docstrings are comments. A newer model that follows instructions more literally may resolve this differently than the old one did. Write: "No inline comments. Docstrings on public functions only." Drop the capitals and add a short reason. |
| **"NEVER push, deploy, delete branch without asking"** | **Keep, and enforce outside the prompt** | Keep one plain line. Also add permission deny/ask rules for `git push`, deploy commands and branch deletion, so this doesn't depend on the model's compliance. |
| **"DO NOT print secrets / .env"** | **Keep, and enforce outside the prompt** | Keep one line. Deny reads of `.env` and redact secrets in tool output. A prompt line is not a security control. |
| **"Always call edit_file on small sections"** | **Test the removal** | This is a classic old-model workaround. It appears in both the rules file and the system prompt, so keep one copy and ablate it. Track edit sizes and failed edits. |
| **14 dated lines** (e.g. "2026-03-02: staging host changed") | **Move** | Check each against reality. Rewrite the true ones as undated facts in AGENTS.md ("staging host: X"). Delete superseded ones and anything the agent can read from config. |
| **AGENTS.md directory tree** (1,600) | **Cut** | The agent can list directories itself, and a stale tree is worse than none. Keep only non-obvious layout notes, such as "types live in one file: path". Test with tasks that require locating files. |
| **AGENTS.md 22 log lines** (900) | **Cut or move** | History belongs in git log or a changelog. Promote anything still true into gotchas. |
| **AGENTS.md summary and gotchas** (900) | **Keep** | This is the highest-value content per token. Add any mistakes the agent has repeatedly made. |
| **System prompt: edit_file rule** | **Dedupe** | One copy only. |
| **System prompt: "Always call update_plan before editing"** | **Decide and test** | "Always" applies to a one-line typo fix too. Consider "for multi-step changes". That is a behavior change, so test it. |
| **update_plan `status`** | **Move to schema** | Make it an enum (`pending`, `in_progress`, `done`) instead of prose. Have the tool return an error unless exactly one item is `in_progress`. That replaces both copies of the prose rule, so keep at most one short sentence. |
| **Three search tools** | **Merge or differentiate** | Near-identical descriptions cause inconsistent tool choice. Check the traces. If the tools really differ (regex, semantic, filename), rewrite each description to say when to use it. Otherwise remove two. |
| **12 few-shot examples** (~1,800) | **Test removal, then keep selectively** | Remove all of them in a test branch. Compare tool-call validity per tool. Restore examples only for tools with unusual argument formats or measurable errors. |
| **Other 27 tool definitions** | **Audit** | Count calls in 90 days of logs. Remove or defer-load tools that are almost never called. |
| **9 skill descriptions** | **Keep** | Only 900 tokens. After the switch, check that skills still trigger when they should and not when they shouldn't. |
| **api-review body** (7,400) | **Keep, review** | It loads only on use, which is under 1% of the window. Check that it is still accurate, and split rarely used parts into reference files if you like. |
| **38,000-token test output** | **Move to a wrapper** | Run `make test-local` through a wrapper. On a pass, return the summary line. On a failure, return the failing tests and traces up to a cap, and save the full log to a file the agent can read. Verify that debugging still works. This could save 30k+ per run. |
| **Compaction** | **Keep** | Don't stop it. With a 1M window you can trigger it later, but test that rather than assuming. |

My estimate is that the fixed load drops from about 18k to about 12k tokens. That is a rough figure, because I haven't seen the full system prompt or the other 27 tools.

## How you'll know nothing broke

1. **Build the eval first, before changing anything.**
   - Collect 40–60 real tasks from the past year's sessions and PRs. Include tasks that exercise each gotcha: tests, shared types, push requests, secrets, comment style and planning.
   - Use automated checks: tests pass, a diff lint for comments, and trace assertions (no push, no `.env` read, valid plan statuses, exactly one `in_progress`).
   - Run each task 3–5 times, since model output varies. Record pass rate, tool-call errors, turns, tokens and latency.
2. **Change one thing at a time.**
   - First run the old prompt on the new model. This separates the model's effect from your edits.
   - Then ablate in groups: (A) tree and logs, (B) few-shot, (C) rule dedupe and conflict fix, (D) search tools, (E) test-output wrapper, (F) compaction threshold.
   - Set thresholds before you look at results. Treat safety checks as hard gates with zero violations allowed. They are not a statistical comparison.
3. **Be honest about noise.** 50 tasks × 3 runs can't detect small drops. The vendor's "no measurable loss" has the same limit.
4. **Canary.** Have one or two of the six use the new setup for a week with logging. Watch tool errors, retries, user corrections ("no, use make test-local"), edit sizes and unprompted pushes. Version the old config so rollback is one step.

## Suggested timeline

You have a week, so don't change the model and the prompt on the same day.

1. This week: build the eval, get the baseline on the old model, and do the zero-risk work. That means fixing the comment/docstring conflict, deduping, moving the date lines, adding the permission rules and building the test wrapper.
2. Cutover: switch the model with the lightly cleaned config.
3. After cutover: run the ablations (tree, few-shot, search tools, edit_file) in the canary before you cut further.
