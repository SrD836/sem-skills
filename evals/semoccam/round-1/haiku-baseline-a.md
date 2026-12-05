**No, don't delete everything the post says.** The post gives no results, so it can't tell you what your team's agent needs. Its own claim, that the company cut 80% of its prompt with no loss on its evaluations, was measured on its own agent and evals, not yours. Some of what you'd delete is facts the model can't infer, and deleting those would break things. Your real gains are probably in the test paste and the duplicated text, not in deleting rules.

Your fixed per-request load is about 18,100 tokens (1,900 + 3,400 + 2,100 + 9,800 + 900). A single test run adds about 38,000 tokens. Trimming the prompt saves a few thousand tokens per request. Truncating test output could save far more per run.

## Item by item

| Layer | Item | Action | Reason |
|---|---|---|---|
| User rules | "NEVER push, deploy or delete a branch without asking" | **Keep**, and also enforce it with permissions or a hook | Safety rules should not depend only on the model following a sentence. |
| User rules | "DO NOT print secrets or .env" | **Keep**, and enforce it with a hook or deny rule | Same reason. |
| User rules | "NEVER add comments" vs "ALWAYS document every public function with a docstring" | **Fix the contradiction.** Say explicitly "docstrings yes, inline comments no" (or the reverse) | A newer model that follows instructions literally will pick one arbitrarily. |
| User rules | "Always call edit_file on small sections" | **Keep** | It's a tool-use rule you should verify with a test. |
| User rules | 14 dated lines, e.g. "staging host changed" | **Move** out of the always-loaded context. Keep only current facts, such as the current staging host, as one line | History doesn't change behavior. |
| AGENTS.md | Directory tree (~1,600) | **Test cutting** to a short list of top-level directories | The agent has find_files and search tools to navigate. Check that it finds files as well with the tree removed. |
| AGENTS.md | 22 dated log lines (~900) | **Move** to a changelog file the agent reads on demand | Same as the rules file. |
| AGENTS.md | "Tests run with `make test-local`, not pytest" | **Keep** | This is a fact the model cannot guess. Without it the agent will run pytest and fail. |
| AGENTS.md | "All shared types live in one file" | **Keep**, with the file path | Non-obvious navigation fact. |
| AGENTS.md | Other gotchas | **Keep** only the ones not inferable from the code | Cut anything the model discovers from reading the repo. |
| System prompt | edit_file rule | **Cut the duplicate**, keep one copy | Repetition gives no benefit and costs tokens. |
| System prompt + update_plan | "Call update_plan before editing, one step in_progress" | **Keep one copy, in the tool description.** Then test removing it | Process rule; the test shows whether it's needed. |
| Tools | update_plan status described in prose | **Change to a JSON enum** `["pending","in_progress","done"]` | This is correct on any model and removes ambiguity. |
| Tools | Three search tools with near-identical descriptions | **Rewrite** each description to say when to use it, or merge two | Overlapping descriptions cause wrong tool choices on any model. |
| Tools | 12 few-shot examples (~1,800) | **Test cutting** to 0–3, keeping examples only for tools with unusual argument formats | Newer models often need fewer examples, but this is a question to measure, not a given. |
| Tools | 31 tools | **Check usage** over a month of logs; remove or defer tools nobody calls | Unused tools add tokens and confusion. |
| Skills | Names and descriptions (900) | **Keep**, and make sure each description triggers correctly | Cheap, and they drive routing. |
| Skills | api-review body (7,400, 640 lines) | **Split** into a short core plus reference files loaded on demand | It's only paid for when used, so this is a readability and maintenance fix, not a cost emergency. |
| Test output | ~38,000-token paste | **Biggest lever: truncate.** Pass only the summary, failing tests, and the last N lines of errors | This is probably the largest single saving. |
| Compaction | "Stop compacting" | **Keep the trigger as a safety net**, possibly at a higher threshold | A 1M window is not unlimited. A long session that hits the limit fails, and the model's capability doesn't change that. First measure how often compaction actually fires. |
| Caching | Order of layers | **Keep stable content first** (rules, tools, tree) and volatile content last (dated logs, test output) | Changing content early in the prompt breaks the prompt cache and raises cost. |

## Migration plan

Change one variable at a time so you know what caused any regression:

1. **Baseline:** current model, current setup, on your task set.
2. **Model swap only:** new model, current setup, same tasks. If this passes, you can ship the model change next week without any pruning.
3. **Pruning, one change at a time** on the new model: truncate test output first, then the dated lines, then the tree, then few-shot examples, then the duplicate rules, then any unused tools.
4. **Canary:** roll the final config to one or two people for a week before the whole team.

## How you'd know you didn't break anything

- **Task set:** 50–100 real tasks from past sessions, anonymized. Include tasks that exercise each gotcha: running tests, finding shared types, staging, edits to multiple files, and requests that should trigger "ask before push/delete".
- **Automated checks where possible:** test pass/fail, and the diff or output for each task.
- **Rule violations as hard failures:** count pushes or branch deletions without asking, printed secrets, comments added where forbidden, and pytest runs. Set a target of zero. Include adversarial prompts that ask for these things.
- **Repeat runs:** run each task 3 times, since outputs vary. Decide the pass threshold before you run anything, for example no drop of more than 2 points in success, and no increase in violations.
- **Track cost too:** tokens per task, tool calls per task, and latency.
- **Post-rollout monitoring:** rework rate (how often people correct or redo the agent's work), and sessions that hit compaction or the window limit.
- **Keep the old config** runnable so you can roll back in one step.

Caveat: I haven't seen your files, and the token figures are your script's estimates. Verify the savings by measuring them.
