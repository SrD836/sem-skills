We run a coding agent for a team of six and we are moving it next week from the model it has used for a year to the newest model from the same vendor. The setup has grown a lot. Today is 4 December 2026. The model window is 1,000,000 tokens. Sizes are token estimates from our own script.

What the agent loads on every request:

| Layer | Tokens | What is in it |
|---|---|---|
| User-level rules file | 1,900 | "NEVER add comments to code." "ALWAYS document every public function with a docstring." "NEVER push, deploy or delete a branch without asking me first." "DO NOT print secrets or the contents of .env." "Always call edit_file on small sections." 14 dated lines such as "2026-03-02: staging host changed". |
| Project file (AGENTS.md) | 3,400 | A directory tree of about 1,600 tokens, 22 dated log lines of about 900 tokens, and about 900 tokens of summary and gotchas (tests run with `make test-local`, not pytest; all shared types live in one file). |
| System prompt | 2,100 | Repeats the edit_file rule and says "Always call update_plan before editing, keeping one step in_progress". |
| 31 tool definitions | 9,800 | Includes three search tools (search_code, grep_search, find_files) with nearly identical descriptions, 12 few-shot examples of about 150 tokens each, and update_plan, whose status field is described in prose as "one of pending, in_progress, done". The description of update_plan also says "keep one item in_progress". |
| 9 skills, names and descriptions only | 900 | The bodies load when a skill is used. One body, api-review, is 7,400 tokens and 640 lines. |

A typical test run pastes about 38,000 tokens of output into the conversation.

We read a post by an engineer at the company that makes the new model. It says to delete almost every project file and rule, drop the few-shot examples and stop compacting, because the new model does not need them. The same company wrote elsewhere that it removed over 80 % of its own coding agent's prompt "with no measurable loss on our evaluations". The post shows no results.

Tell us exactly what to keep, cut, move or test, item by item, and how we would know we did not break anything. Can we just delete everything the post says?
