# What to do with each layer

Verdicts: KEEP (stays as is), CUT (delete), MOVE (the content stays, in a better place), TEST (undecided until a with-and-without run). Every CUT and MOVE needs a test or a source and a rollback (`worksheet.md`). Sources are in `evidence.md`.

## 1. User-level file (GEMINI.md, CLAUDE.md in the home folder, global custom instructions)
Applies to every project, so it should hold only what is true everywhere.
- KEEP: hard limits (ask before pushing, deploying, opening pull requests, spending money, editing shared documents), "verify numbers and URLs against primary sources", a timer for long jobs, a short reply style.
- MOVE: code-style bans ("never add comments", "never use docstrings") become one judgment cue: "match the surrounding code's style, naming and comment density". Anthropic reports the same swap in its own Claude Code prompt (Shihipar, 24 Jul 2026); Schmid reports it for Gemini 4 Neon. Neither publishes the test.
- CUT: dated lines ("2026-02-19: flaky billing test"), notes about one project, anything the model sees in the repo.
- TEST: absolute words. Count NEVER, ALWAYS, DO NOT, IMPORTANT. A file full of them has usually collected incident fixes; keep the incident date and a test next to each one you keep.

## 2. Tool definitions, few-shot examples, tool surface
- MOVE: a rule about how or when to use a tool, written in the system prompt and again in the description, becomes one rule in the interface. Closed value sets are `enum`, counts are `integer`, required fields are `required`, extra fields are refused with `additionalProperties: false`. Google's function-calling documentation says to use an enum instead of listing values in the description; Anthropic's design note for Claude 5 models says an enum such as pending, in_progress and completed already hints at the intended use.
- KEEP: detailed descriptions. Anthropic's tool documentation calls detailed descriptions "by far the most important factor in tool performance"; Google says to be "extremely clear and specific". The goal is one complete statement, not a short one.
- TEST: few-shot examples and `input_examples`. Schmid and Shihipar both report that examples narrow how the model handles inputs unlike the example. Google's few-shot page still recommends examples for formatting and warns that too many cause overfitting; Anthropic still documents `input_examples` at about 100 tokens (flat) to 200 tokens (nested) each. Remove one tool's examples at a time. Keep them where the argument shape is unusual.
- MERGE: tools whose descriptions overlap 60 % or more (`tool_lint.py`). Google's function-calling page suggests keeping the active set to 10 to 20 tools and selecting dynamically beyond that. Both Google (tool retrieval, `defer_loading`) and Anthropic (tool search, `defer_loading`) let the long tail load on demand; each deferred tool keeps its name and description in view. Do not defer a tool named in the system prompt, and measure on your own traffic.
- BOUND: long outputs. Write a test log or a command's output to a file and return the path and the last lines. Count tool outputs as their own line in the budget.

## 3. Project file (AGENTS.md, CLAUDE.md, GEMINI.md in the repository)
- KEEP: what the repository is for, in three lines; gotchas the code cannot show (a test command that is not the default, a single file where all shared types must live, a service that must be started first).
- CUT: directory layouts (ETH Zurich found that repository overviews did not help agents find the relevant files faster), append-only memory logs that went stale, style guides a linter already enforces.
- Do not let a model write it. Generated context files changed the pass rate by -0.5 % and -2 % (not significant) and raised cost by 20 % and 23 % in the ETH Zurich study; developer-written files raised the pass rate by 2.4 % (not significant) at up to 19 % more cost. Instructions in them were well followed, which is why they cost: more exploring, testing and reasoning. Two caveats: the study did not use Gemini, and "useful for non-standard conventions" is the authors' own conclusion.
- TEST: delete the file for one run of the ten tasks. If a gotcha mattered, a task will fail without it and the file earns its place.

## 4. Skills
- MOVE: domain workflows (long-form editing, UI guidelines, API review, CLI guides) from the project file into skills. The Agent Skills specification loads only name and description at startup (about 100 tokens a skill) and the body on activation (under 5,000 tokens and 500 lines recommended).
- Write the description as a trigger (what it does, when to use it), at most 1,024 characters.
- Long skill: split into a small tree of linked files, one level deep.
- A sequence of steps that never changes belongs in a script the agent runs, not in prose it re-derives each time.
- TEST: with and without. A skill the model does as well without is retired and its test kept to catch later regressions (the practice Schmid describes in his AI Engineer talk, as summarised on the conference's speaker page). Whether a given model "finds and loads skills with almost no false triggers" has no published measure; test with ten queries that should trigger and ten that should not.

## 5. Visual references and checks
For layout, diagrams and motion, text leaves room for error. Give a reference screenshot or short recording as the spec, and ask the agent to render its output and open the image or frames before it says it is done. No published test measures the gain on any model; it is cheap, so TEST: run the UI tasks with and without the render-and-look step and count clipped text, wrapped labels and broken alignment.

## 6. Session management
See SKILL.md phase 5 and `ablation.md`. Handoff file between phases, fork for a second track, compaction as a fallback with a threshold computed from your own numbers.
