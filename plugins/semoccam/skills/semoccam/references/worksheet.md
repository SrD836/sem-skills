# The context diet sheet

Seven headings, in this order, so `scripts/sheet_lint.py` can check it. Keep the column names. A filled example is in `../examples/stack/sheet.md`.

## 1. Budget
| Layer | Always loaded (tokens, estimate) | Loaded on demand | Share of window |
|---|---|---|---|
| User rules | | | |
| Project file | | | |
| System prompt | | | |
| Tool definitions | | | |
| Skills (names and descriptions) | | skill bodies when activated | |
| Tool outputs per request (typical) | | | |

`Total always loaded: N tokens = X % of W (a + b + c = N).` Then one line on what is paid again on every request, and on whether the prefix stays stable.

## 2. Items
| # | Layer | Item | Verdict | Why | Evidence or test | Rollback |
|---|---|---|---|---|---|---|

One row per named item (a rule, a tool, a file, a skill, an example). Verdict is KEEP, CUT, MOVE or TEST. "Evidence or test" is a source from `evidence.md`, or the variant name in the test plan. "Rollback" is how to undo it (git restore, the path of the copy). KEEP rows that protect safety say "never cut".

## 3. Conflicts
Each contradictory pair: where each lives, which layer wins, which survives, the judgment cue that replaces the loser.

## 4. Test plan
Tasks, runs, variants, the pass check fixed in advance, the decision rule, who runs it.

## 5. Handoff and compaction
The handoff format in use, where it is stored, and the compaction numbers (S, D, P) from the user's logs, or "not measured yet, no threshold set".

## 6. Review
A date (YYYY-MM-DD), the trigger "when the model changes", an owner.

## 7. Claims and limits
Claims from the request, marked supported, partly supported, unsupported or not found, with source and sample size. Then what was not seen or tested.
