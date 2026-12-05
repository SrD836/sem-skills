# Context diet sheet: acme-billing agent, moving to a new model, 2026-12-04

## 1. Budget

| Layer | Always loaded (tokens, estimate) | Loaded on demand | Share of window |
|---|---|---|---|
| User rules (GEMINI.md) | 350 | none | 0.04 % |
| Project file (AGENTS.md) | 101 | none | 0.01 % |
| System prompt (system.md) | 68 | none | 0.01 % |
| Tool definitions (6 tools) | 445 | none | 0.04 % |

Total always loaded: 964 tokens = 0.1 % of 1,000,000 (350 + 101 + 68 + 445 = 964, window from the model card).

The files are small. Their cost is in the conflicts they create, not in the window they fill.

## 2. Items

| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|
| 1 | User rules | "NEVER add comments" | MOVE | Clashes with the docstring rule on line 4 | Test t01 to t10 with the judgment cue "match the comment density of the surrounding code" | git restore GEMINI.md |
| 2 | User rules | Eight dated lines (2026-01-14 to 2026-05-27) | CUT | Memory log that went stale, none checked since | Run the 10 tasks with and without; ablate_report.py | git restore GEMINI.md |
| 3 | User rules | "Ask for approval before pushing, deploying" | KEEP | Safety limit, never cut | Not tested, not cut | none needed |
| 4 | Tool rules | update_plan rule in system.md | MOVE | Same rule already in the tool description | Enum on status in the schema, then run the plan tasks | git restore system.md |
| 5 | AGENTS.md | Directory tree (12 lines) | CUT | The agent can read the repo | Run the 10 tasks with and without | git restore AGENTS.md |
| 6 | AGENTS.md | `make test-local` gotcha | KEEP | Cannot be inferred from code | Not cut | none needed |
| 7 | Tools | search_code, grep_search, find_files | TEST | Descriptions overlap, one tool may be enough | Keep grep_search only, run the 10 tasks 3 times each | git restore tools.json |

## 3. Conflicts

"NEVER add comments to code" (GEMINI.md line 3) against "ALWAYS write docstrings" (line 4). Resolution: keep the docstring rule, replace the ban with one judgment cue.

## 4. Test plan

Ten tasks from the last month's tickets, 3 runs each, per variant: full, no-dated-lines, no-tree, one-search-tool. The pass check is `make test-local` plus a reviewer read, decided before running. Tokens are read from the run logs. Decision rule: a variant stays cut only when the pass count does not fall and the token count does not rise; the sign test needs at least 6 discordant pairs to see a loss, so a clean result is "no loss detected", not proof.

## 5. Handoff and compaction

Write `handoff.md` at each phase change (goal, verified decisions, files, open questions, next step) and check it with handoff_check.py. For compaction, compute the threshold from this project's own logs with compaction_calc.py: post-compaction size, growth per step and rediscovery penalty. Those three numbers are not measured yet, so no threshold is set.

## 6. Review

Re-run the test plan on 2027-01-15 and every time the model changes. Owner: the person who changes the model. Keep the old files in git so any cut can be undone.

## 7. Limits

Nothing here was run on the new model. The ten tasks come from one repository. Token counts are estimates (characters / 4).
