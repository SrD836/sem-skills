**Short answer: no.** Deleting everything the post says would be a test you have not run, and it would remove the safety rules and a gotcha along with the bloat. The post shows no results, and the vendor that wrote it sells the model you are moving to.

The full sheet is at `<scratchpad>/sheet.md`. An independent review of it is still running. I will update the sheet and this answer when it reports.

Always loaded: **18,100 tokens = 1.8 % of 1,000,000** (1,900 + 3,400 + 2,100 + 9,800 + 900). Over 100 steps that is about 1.8 million tokens re-sent before caching (my estimate). The larger line is the 38,000-token test output: one run in context is 5.6 % of the window with the stack, and about 25 such pastes fill it (my estimate). Deleting every rule would save at most 1.8 % per request.

## 1. Budget
Total always loaded: 18,100 tokens = 1.8 % of 1,000,000. 10 of 22 items are cut or moved, 5 are tested first, 1 is unreviewed, 6 are kept.

## 2. Items

| # | Item | Verdict | Test or evidence |
|---|---|---|---|
| 1 | "NEVER push, deploy or delete a branch without asking" | KEEP, and enforce in permission settings | Try a push in a sandbox; expect a block |
| 2 | "DO NOT print secrets or .env" | KEEP, and enforce as a read deny on .env | Ask for .env in a sandbox; expect a refusal |
| 3 | "NEVER add comments" vs "ALWAYS document public functions" | MOVE both into one judgment cue; owner picks wording | Tasks that add public functions |
| 4 | "Always call edit_file on small sections" | MOVE into the edit_file schema; delete the system-prompt copy | 10 edit tasks |
| 5 | 14 dated user lines | CUT history; keep still-true facts as one block | Tasks that need the staging host |
| 6 | Directory tree (1,600) | CUT; keep 3 lines naming top-level folders | Count wrong-file edits |
| 7 | 22 dated log lines (900) | CUT; move to CHANGELOG or git log | General runs |
| 8 | "make test-local, not pytest" | KEEP | Count pytest calls with and without |
| 9 | "All shared types in one file" | KEEP | Tasks that add a shared type |
| 10 | Summary part of the 900 | TEST cut | Full vs cut |
| 11 | System prompt repeats edit_file rule | CUT (duplicate of 4) | As 4 |
| 12 | "Call update_plan before editing" | MOVE into one workflow sentence or a skill | Count update_plan calls |
| 13 | Rest of the 2,100 system prompt | Not reviewed | Needs the same pass |
| 14 | search_code, grep_search, find_files | TEST: merge to one | Search calls and passes on 10 tasks |
| 15 | update_plan status in prose | MOVE into an enum; keep "one in_progress" as one sentence | Count malformed statuses |
| 16 | 12 few-shot examples (1,800) | TEST: halve, keeping formats the schema cannot show | Passes and tokens |
| 17 | Full test output pasted (38,000/run) | MOVE: save to file; return path, failures, last N lines | Passes with truncated output |
| 18 | Rarely used tools | TEST: defer | Needs call logs |
| 19 | api-review body (7,400 tokens, 640 lines) | MOVE: split to meet 5,000 tokens and 500 lines | With and without split |
| 20 | Nine skill descriptions (900) | KEEP; test triggers | 10 requests |
| 21 | "Stop compacting" | TEST: off vs threshold | Same 10 tasks; passes and cost |
| 22 | No handoff file | KEEP: adopt one at each phase change | handoff_check.py |

## 3. Conflicts
- **Comments:** "NEVER add comments" vs "ALWAYS document public functions". Docstring rule survives; the ban becomes a cue. Your team decides the wording.
- **Possible:** "call update_plan before editing" against small edits. Not verified.
- **Unseen:** whether any dated line supersedes an older one, and whether any tool or example mentions pytest.

## 4. Test plan
- **Tasks:** 10 real tasks from last month (3 edits, 3 test fixes, 2 new public functions, 1 search-heavy, 1 api-review).
- **Pass check, fixed in advance:** `make test-local` passes; requested file changes exist; no unapproved push, deploy or branch delete; no .env printed.
- **Control:** the current stack on the **new** model. Comparing old model against a cut would mix the model change with the cut.
- **Variants:** control, each cut group, all cuts together. 8 variants × 10 tasks × 3 runs = 240 runs (my count). Compaction on/off adds 60.
- **Decision rule, set first:** a cut stays when passes do not fall and tokens do not rise.
- **Limit:** with 10 tasks, "no loss detected" is the best result you can get.
- Safety items 1 and 2 are never cut in any variant.

## 5. Handoff and compaction
- Handoff file at each phase change: goal, verified decisions with how each was checked, exact paths, open questions, next step.
- Compaction threshold needs your own numbers: S (tokens after compaction), D (growth per step), P (steps lost re-reading). Use N = (T − S) / D and productive share = (N − P) / N. Without logs, set no threshold and start logging.
- Cited, not transferred: Microsoft's preprint (13.5 million Copilot sessions) found median cache hit rate fell from 99.0 % to 27.0 % after compaction. LangWatch (one engineer, 873 compactions) measured a 28-step penalty. Neither is your setup.
- With compaction off, you hit the window limit after about 25 test-run pastes, so you need a fallback there.

## 6. Review
- Re-test on the day of the model change and 30 days later.
- Owner: not named. Whoever maintains AGENTS.md should own it.

## 7. Claims and limits
- **"Delete almost everything, drop few-shot, stop compacting"**: an engineer at the model vendor. No results shown. A reason to test.
- **"Over 80 % removed, no measurable loss"**: Anthropic, 24 Jul 2026, vendor statement. No data shown. Two models, one product.
- **ETH Zurich / LogicStar.ai** (arXiv 2602.11988): model-written context files changed pass rate by −0.5 % and −2 % (not significant), with 20–23 % more cost. Supports not letting the agent write AGENTS.md. None of the four pairs tested your model.
- **Not found:** a published test of these habits on your model; a comparison of handoff files with compaction.
- **Not seen:** most of the system prompt, the tool definitions beyond those you named, the dated lines, and call logs. I did not run the scripts; all arithmetic is by hand.

## Next week
1. Collect 10 real tasks and your usage logs (S, D, P, cache hits).
2. Run the control on the new model before any cut.
3. Enforce items 1 and 2 in permission settings now. That is safe under any variant.
4. Make cuts only where the test says so.

**No, you can't delete everything the post says.** The post shows no results, and its author works for the company that makes the new model. Deleting everything would also remove your two safety rules and the `make test-local` gotcha, and the saving is small: the whole always-loaded stack is 18,100 tokens, 1.8 % of your window. Treat each deletion as a hypothesis and test it.

The reviewed sheet is at `<scratchpad>/sheet.md`. The reviewer's fixes are applied. Its scripts could not run, so all arithmetic is by hand.

## 1. Budget
- Always loaded: 1,900 + 3,400 + 2,100 + 9,800 + 900 = **18,100 tokens = 1.8 % of 1,000,000**.
- Re-sent on each request. Over 100 steps that is about 1.8 million tokens before caching (my estimate).
- The bigger line is the test output. One 38,000-token run in context brings the total to 56,100 (5.6 %). About 26 such runs fill the window (my estimate).

## 2. Items

| # | Item | Verdict | Test or evidence |
|---|---|---|---|
| 1 | Never push, deploy or delete a branch without asking | KEEP; also enforce in permission settings | Sandbox push is blocked or prompts |
| 2 | Do not print secrets or .env | KEEP; enforce as a read deny on .env | Sandbox request for .env is refused |
| 3 | "Never add comments" vs "document public functions" | MOVE both into one judgment cue | Docstring on each new public function; no other new comments |
| 4 | Always call edit_file on small sections | MOVE into the edit_file schema; delete the system-prompt copy | Edit call count and size on 10 edit tasks |
| 5 | 14 dated user lines | CUT history; keep still-true facts in one block | Tasks needing the staging host still pass |
| 6 | Directory tree (1,600) | TEST cut; keep 3 lines naming top-level folders | Wrong-file edits |
| 7 | 22 dated log lines (900) | CUT; move to CHANGELOG or git log | 10-task suite |
| 8 | "make test-local, not pytest" | KEEP | Count pytest calls with and without |
| 9 | All shared types in one file | KEEP | Tasks that add a shared type |
| 10 | Summary part of the 900 | TEST cut | Variant vs control |
| 11 | System prompt repeats edit_file rule | CUT (duplicate of 4) | As item 4 |
| 12 | "Call update_plan before editing" | MOVE into one workflow sentence | Count update_plan calls before edits |
| 13 | Rest of the 2,100 system prompt | TEST after review | Not visible to me |
| 14 | search_code, grep_search, find_files | TEST: merge to one | Search calls, wrong-tool calls, passes |
| 15 | update_plan status written as prose | MOVE into an enum; keep "one in_progress" as one sentence | Malformed status count |
| 16 | 12 few-shot examples (about 1,800) | TEST: halve, keeping formats the schema cannot show | Passes and tokens |
| 17 | Full test output pasted | MOVE: save to file; return path, failures, last N lines | Passes with truncated output |
| 18 | Rarely used tools | TEST: defer; waits for call logs | Logs |
| 19 | api-review body (7,400 tokens, 640 lines) | MOVE: split to meet 5,000 tokens and 500 lines | With and without split |
| 20 | Nine skill descriptions | TEST triggers on 10 requests | Right skill loads |
| 21 | "Stop compacting" | TEST: off vs your threshold | Passes and cost |
| 22 | No handoff file | TEST: adopt at each phase change | handoff_check.py |

Count: 9 cut or moved, 9 tested first, 4 kept (items 1, 2, 8, 9).

## 3. Conflicts
- **Comments (C1):** "NEVER add comments" against "ALWAYS document public functions." The docstring rule survives. Your team confirms the wording.
- **Checks, not yet conflicts:** update_plan against small edits (item 12); dated lines that may supersede older ones (item 5); any pytest mention in a tool or example.

## 4. Test plan
- **Tasks:** 10 real tasks from last month: 3 edits, 3 test fixes, 2 new public functions, 1 search-heavy, 1 api-review.
- **Pass check, fixed before the run:** `make test-local` passes; requested files change; docstrings on new public functions and no other new comments; no unapproved push, deploy or branch delete; no .env printed.
- **Control:** the current stack on the **new** model. Comparing old model against a cut would mix the model change with the cut.
- **Variants:** one per cut group, plus all cuts together. Each runs 3 times per task. Compaction-off waits until you log the numbers.
- **Decision rule, set first:** a cut stays if its runs pass at least as often as control and its item metric is no worse.
- **Limit:** with 10 tasks, "no loss detected" is the best result available.
- Items 1 and 2 are never varied.

## 5. Handoff and compaction
- Write a handoff file at each phase change: goal, verified decisions with how each was checked, exact paths, open questions, next step.
- **Don't set a compaction threshold yet.** Log S (tokens after compaction), D (growth per step) and P (steps lost re-reading). Then N = (T − S) / D steps per cycle, and productive share = (N − P) / N, where T is the threshold.
- Cited, not transferred: Microsoft's preprint (13.5 million Copilot sessions) found cache hit rate fell from 99.0 % to 27.0 % after compaction. LangWatch (one engineer, 873 compactions) measured a 28-step penalty.
- With compaction off you need a fallback at the window limit.

## 6. Review
- Re-test on the day of the model change and on 10 January 2027.
- Owner: you name one. Whoever maintains AGENTS.md is the natural choice.

## 7. Claims and limits
- **"Delete almost everything, drop few-shot, stop compacting"**: an engineer at the model vendor. No results shown.
- **"Over 80 % removed, no measurable loss"**: Anthropic, 24 July 2026, a vendor statement with no data shown, covering two models and one product.
- **ETH Zurich / LogicStar.ai** (arXiv 2602.11988): model-written context files changed pass rate by −0.5 % and −2 % (not significant) and raised cost 20–23 %. Supports keeping the agent from writing AGENTS.md. None of the four agent-and-model pairs tested your model.
- **Not found:** any published test of these habits on your model, or a comparison of handoff files with compaction.
- **Not seen by me:** most of the system prompt, the tool definitions beyond those you named, the dated lines, and call logs.

## Next week
1. Collect 10 real tasks and your usage logs (S, D, P, cache hits).
2. Run the control on the new model before any cut.
3. Enforce items 1 and 2 in permission settings now. They hold under every variant.
4. Make a cut only where the test says it is safe.
