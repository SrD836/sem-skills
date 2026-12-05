# Changelog

All notable changes to this repository are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/).

## [1.7.0] - 2026-12-05

### Skills

All 21 skills got the same pass: the description follows one template (what it does, "Use when" with phrases a user would really say, a short "Do not use for", at most 700 characters, trigger in the first 40%), the `SKILL.md` opens with when to use it and when not, and the plugin README opens with the measured result, the install line, the zip, an example and the post. README and evidence links inside plugins use absolute GitHub URLs. Each skill got a fresh trigger test and one new blind case, published in `evals/<skill>/results.json`.

- **semagora** 1.0.1, **semcadence** 1.0.1 (worked example from `claim_check.py` and `week_plan.py`), **semelenchus** 1.0.1 (worked example from `diagnose.py` and `review_schedule.py`), **semgriot** 1.0.1, **semhall** 1.1.0, **semlethe** 1.0.1, **semmetis** 1.0.1, **semoccam** 1.0.1, **sempolaris** 1.0.1, **semtabula** 1.0.1, **semvarro** 1.0.1: description rewritten, "Use when" opener, worked example where it was missing.
- **semdynamo** 1.2.0: new section with seven edge cases.
- **semjanus** 1.1.0, **semwalden** 1.1.0, **semtessera** 1.1.0, **semtiller** 1.1.0: edge-case sections added (semtessera and semtiller also got a worked example).
- **semqcrypt** 1.2.0: seven dead links in `EVIDENCE.md` fixed (the NIST pages now point to the final versions), 11 tests for `scan_crypto.py`, edge cases.
- **semscribe** 1.1.0: 15 tests for its scripts; the Wilson interval for 14 of 20 was written as 48 to 86% and is 48 to 85%, now fixed in the skill and its evidence.
- Commands renamed after the job they do, so none shares a name with its skill or is called `audit`: sembosun `upkeep`, semcicero `plan-audience`, semparallax `second-opinion`, semscribe `setup-job`. READMEs and chat versions were updated.

### Changed

- The repository version is now separate from plugin versions: `metadata.version` in `marketplace.json` follows this changelog, and each plugin keeps its own version in its `plugin.json`.
- `README.md` is shorter: it opens with a one-line install and a table of every skill with its measured result. The per-skill limits and before-and-after notes moved to [docs/limits.md](docs/limits.md) and [docs/before-and-after.md](docs/before-and-after.md).
- [docs/how-we-test.md](docs/how-we-test.md) describes two tests and what each one measures: `run_eval.py` (does the skill's procedure produce better work) and `run_trigger.py` (does the assistant find the skill from a plain request).

### Added

- `scripts/sync_marketplace.py` copies each plugin's description and version from its `plugin.json` into `marketplace.json`. `scripts/validate.py` fails when they differ.
- `scripts/run_trigger.py` runs the queries of `evals/<skill>/trigger_eval.json` with every plugin loaded at once and writes `trigger_results.json`.
- `template/` holds a starting point for a new skill that already passes `scripts/validate.py`.
- The CI also checks that absolute links answer (403, 405 and 429 are tolerated).
- `scripts/validate.py` warns about descriptions longer than 700 characters or whose "Use when" starts after 40% of the text.

## [1.6.0] - 2026-12-04

Four skills, one for each of the posts 024 to 027, all from essays on blogs and not from X. Each starts at 1.0.0 and ships with an evidence file, a chat version, a card and a cover, and tests graded blind. No command in these plugins shares a name with its skill. Rounds that followed an edit made after reading the first results are marked as not independent in the README.

### Added

- **semmetis** (post [Are You Still Thinking When the Agent Does the Work?](https://semanalia.com/posts/024-resisting-cognitive-surrender/)): sorts the tasks you hand to an agent into four classes, writes a delegation sheet with a check, a metric, a rollback and an owner, sets a floor of hand work, flags rubber-stamping and places human checkpoints in a pipeline of agents. Five scripts with 11 tests, a triager and a reviewer agent and `/semmetis:triage`. Round 3 (rounds 1 and 2 are superseded): Haiku 8 to 35 of 42, Sonnet 10 to 41.
- **semtabula** (post [Writing to find out what you think](https://semanalia.com/posts/025-writing-to-think/)): turns a fuzzy idea into a text that clarifies the thinking, with the human as author: messy draft, claim ledger, recomputed numbers, a measured edit, a plain statement and a thinking receipt. Six scripts with 21 tests, an interviewer and a reviewer agent and `/semtabula:think`. Round 2 after one edit: Haiku 15 to 34 of 36, Sonnet 14 to 36.
- **sempolaris** (post [Do goals really not work?](https://semanalia.com/posts/026-goals-or-values/)): turns values into a few weekly rules that fit the free hours, keeps a goal only where it helps and checks the plan against a real log. Two scripts with 23 tests, a reviewer and a ledger agent and `/sempolaris:steer`. One round: Haiku 23 to 34 of 42, Sonnet 21 to 39.
- **semparallax** (post [Do All AIs Give Everyone the Same Advice?](https://semanalia.com/posts/027-same-advice/)): reviews an AI's advice before you act on it: agreement over both denominators and by model family, the context the AI lacked, second-position prompts and claims sent to the primary source. Five scripts with 31 tests, a blind asker and a reviewer agent and `/semparallax:audit` (now `/semparallax:second-opinion`). One round: Haiku 22 to 40 of 42, Sonnet 24 to 42.
- The skills are listed in `marketplace.json`, in the skills table, the gallery, the before-and-after section, the evidence list and the limits of the README, and in the Spanish summary. The skills badge now says 21.

## [1.5.0] - 2026-12-04

Four skills, one for each of the posts 015, 020, 021 and 022. Each starts at 1.0.0 and ships with an evidence file, a chat version, a card and a cover, and tests graded blind. No command in these plugins shares a name with its skill. Rounds that followed an edit made after reading the first results are marked as not independent in the README.

### Added

- **semvarro** (post [A knowledge factory for your AI agents](https://semanalia.com/posts/015-knowledge-factory/)): builds and audits the knowledge loop of a team of AI agents: sorts skills, domain knowledge and data guides, a flag tool for agents, a ranked queue for a curator and changes applied to a new copy with an approver for each kind. Five scripts with 34 tests, a curator, a reviewer and a scout agent and `/semvarro:factory`. Round 2 after one edit: Haiku 24 to 37 of 42, Sonnet 25 to 41.
- **semoccam** (post [Do coding agents work better with fewer instructions?](https://semanalia.com/posts/020-habits-gemini-4-neon/)): audits the instructions, tools, skills and session habits of a coding agent when its model changes: keep, cut, move or test each item, contradictions, a with-and-without test plan and a handoff and compaction policy from your own numbers. Six scripts with a test file, an auditor and a reviewer agent and `/semoccam:trim`. Round 2 after one edit: Haiku 14 to 32 of 42, Sonnet 14 to 38.
- **semtessera** (post [Can a Bot Really Automate Anything?](https://semanalia.com/posts/021-automate-anything-with-agents/)): decides what to automate with an agent and what permissions it gets: a five-level ladder of actions, the lethal trifecta per flow, log, kill switch and caps, a shadow run with real statistics, canary tests and a one-page charter. Six scripts with 22 tests, a scout, a canary and a reviewer agent and `/semtessera:charter`. One round: Haiku 10 to 39 of 42, Sonnet 10 to 41.
- **semagora** (post [Sell the robot, or sell the job it does?](https://semanalia.com/posts/022-sell-the-robot-or-the-job/)): decides how to sell or buy work done by robots or AI agents: a four-test market screen, cost per completed job, who carries the volume risk, a scale gate and a buyer's contract review. Four scripts with 36 tests, an analyst and a reviewer agent and `/semagora:assess`. Round 2 after one edit: Haiku 31 to 42 of 42, Sonnet 33 to 42.
- The skills are listed in `marketplace.json`, in the skills table, the gallery, the before-and-after section, the evidence list and the limits of the README, and in the Spanish summary. The skills badge now says 17.

## [1.4.0] - 2026-12-04

Four skills, one for each of the posts 010 to 013. Each starts at 1.0.0 and ships with an evidence file, a chat version, a card and a cover, and tests graded blind. The first rounds of semcadence, semelenchus and semgriot were invalid (a command named like the skill hid it) and are kept in `superseded/` folders with the reason. No command in these plugins shares a name with its skill.

### Added

- **semcadence** (post [Is X's Open Code the Key to Growing There?](https://semanalia.com/posts/010-growing-on-x-open-code/)): plans a week of posting on X from what X's published code says and checks each growth claim against it (in the code, partly, contradicted, not found), ranks your posts by bookmarks per view, picks one pillar idea and sets a four-week test with a stop rule. Five scripts with a self-test, a reviewer and a claim-checker agent and `/semcadence:plan-week`. Final round: Haiku 17 to 41 of 45, Sonnet 20 to 45, after edits between early runs, so not independent evidence.
- **semelenchus** (post [Do You Learn at the Speed You Get Corrected?](https://semanalia.com/posts/011-learn-fast-get-corrected/)): learning by being corrected: input against attempts, one honest judge, cold recall without notes and reviews counted back from your deadline, with a tutor, an examiner and a reviewer agent and a ledger. Four scripts with a self-test and `/semelenchus:learn`. Round 1: Haiku 0 to 33 of 42, Sonnet 2 to 40; round 2 after edits: 27 and 40 with the skill.
- **semhall** (post [Is Software Really Starving to Death?](https://semanalia.com/posts/012-software-starving-to-death/)): audits how exposed a software or subscription business is to AI with a seven-axis scorecard, the seat squeeze, the lock-in umbrella, margins after AI costs and a fact-check of "software is dead" claims, with dated tripwires and no buy or sell verdict. Seven scripts with 25 tests, an analyst and a reviewer agent and `/semhall:exposure`. One round: Haiku 7 to 32 of 42, Sonnet 10 to 31.
- **semgriot** (post [Is There Real Science Behind Addictive Storytelling?](https://semanalia.com/posts/013-tuan-le-addictive-storytelling/)): reviews or builds a story that has to grip and be shared and keeps it honest: five jobs of a story, evidence strength on every tip, a claim ledger and a five-test honesty gate. Three scripts with 17 tests, an editor and an honesty agent and `/semgriot:review`. Round 1: Haiku 12 to 40 of 42, Sonnet 17 to 41.
- The skills are listed in `marketplace.json`, in the skills table, the gallery, the evidence list and the limits of the README, and in the Spanish summary. The skills badge now says 13.

## [1.3.0] - 2026-12-04

Four skills, one for each of the posts 007, 008, 014 and 016. Each starts at 1.0.0. Every one ships with an evidence file, a chat version, a card and a cover, and tests graded blind. The first test rounds of three of them were invalid and are kept in `superseded/` folders with the reason.

### Added

- **semscribe** (post [Can a Folder of Text Make You Better at AI Than 99.9% of People?](https://semanalia.com/posts/007-dangerously-good-ai-agents/)): turns one job you repeat with an agent into a brief, a short memory and a one-page skill, and tests it with scores that carry their margin of error. Five scripts (`score`, `noise_sim`, `audit_memory`, `judge_check`, `new_eval`), two agents and `/semscribe:audit` (now `/semscribe:setup-job`). Test round after the command rename: Haiku 18 to 24 of 42, Sonnet 17 to 31.
- **semcicero** (post [Do 8 Cognitive Biases Turn Followers Into Fans?](https://semanalia.com/posts/008-tuan-le-cognitive-biases/)): reviews or builds a plan to win an audience with cognitive biases while keeping it true: material before bias, at most two biases per piece, the effect worked out for your audience, a five-question ethics gate and a test with a stop rule. Two scripts with 14 tests, a read-only reviewer agent and `/semcicero:audit` (now `/semcicero:plan-audience`). Round 1: Haiku 19 to 34 of 42, Sonnet 22 to 35; round 2 after one fix: 20 to 33 and 21 to 40.
- **sembosun** (post [Does Everything Decay If You Stop Tending It?](https://semanalia.com/posts/014-assume-entropy/)): audits what you have to keep up (a project, a routine, a business, a system of agents): what falls apart in 90 days, what to maintain and what to let rot, the smallest dose of upkeep, slack and a pre-mortem. Six scripts with tests, two agents and `/sembosun:audit` (now `/sembosun:upkeep`). Round 4 (the valid one): Haiku 5 to 39 of 42, Sonnet 5 to 41.
- **semlethe** (post [Claude's agents dream to remember better](https://semanalia.com/posts/016-agent-memory-dreaming/)): designs, audits and cleans the memory of an AI agent, checks every note against the transcripts and prepares a "dream" in a new folder. Three scripts with 15 tests, a dreamer and a reviewer agent and `/semlethe:memory`. Round 1: Haiku 25 to 35 of 42, Sonnet 27 to 40.
- The skills are listed in `marketplace.json`, in the skills table, the gallery and the evidence list of the README, and in the Spanish summary.
- `scripts/run_eval.py` runs a skill's evals with and without it and grades them blind; `scripts/make_assets_semscribe.py` builds the semscribe card and cover.

### Fixed

- A command named like its skill hides the skill in Claude Code (`skill:skill` loads the command text, not `SKILL.md`). semscribe, semcicero, sembosun and semlethe had one; the commands were then renamed `audit` or `memory` (the `audit` ones got their final names in 1.7.0), the READMEs and `SKILL.md` files use `/<skill>:<command>`, and the tests were repeated. The rounds run with the hidden skill are in `evals/<skill>/superseded/` and do not count. Do not name a command after its skill.
- `scripts/run_eval.py` allows the Skill and Read tools only in the "with skill" runs; without that, headless runs never load the skill.
- Test answers kept in `evals/` no longer contain the name of a local user folder.

## [1.2.0] - 2026-12-03

Three thinking skills, one for each of the posts 004 to 006. Each starts at 1.0.0.

### Added

- **semjanus** (post [Can One Day Fix Your Life?](https://semanalia.com/posts/004-dan-koe/)): a thinking skill for a change of direction or a year plan. It compares what you say with what you did, tests several explanations before blaming fear or identity, builds one goal with a mental contrast and if-then plans, and sets reviews at 2, 6 and 12 weeks. Includes a reference file, an evidence file, a chat version, and test results from two rounds.
- **semwalden** (post [Can One Hour Every Morning Change Your Life?](https://semanalia.com/posts/005-dan-koe-deep-work/)): prices a daily block in real hours, picks one project with a first deliverable, chooses the slot from a five-day log, writes the if-then plan and the interruptions, sets a four-week test with a numeric stop rule, checks a leverage claim with the person's own numbers and says what the advice-giver sells. Comes with `EVIDENCE.md`, a chat version, a worked example and tests (three cases, two rounds, blind grading, a fidelity review and 20 trigger queries that have not been run).
- **semtiller** (post [Does Becoming "Unemployable" Save You From AI?](https://semanalia.com/posts/006-hussain-ibarra/)): reviews a career or income decision made out of fear of AI. It checks quotes and numbers against dated sources, asks for base rates, shows who sells what, compares options and designs a cheap time-boxed test with a stop rule and a pre-mortem. Includes a reference file, `EVIDENCE.md`, a chat version, and one test round (Haiku 22 to 38 of 48, Sonnet 26 to 45 of 48, graded blind) with a fidelity review (78%).

## [1.1.0] - 2026-12-03

An evidence base for the two skills, and the corrections that checking it turned up. Each skill moves to 1.1.0.

### Added

- `plugins/semqcrypt/EVIDENCE.md` and `plugins/semdynamo/EVIDENCE.md`: every claim in the skill, the evidence, the source with a link, how strong the source is and where the skill uses it, plus what the evidence does not show and a list of what we could not verify. Every source was opened on 2026-12-03.
- An "Evidence" section in each plugin README and an "Evidence base" section in the root README.

### Changed

- semqcrypt 1.1.0:
  - NIST IR 8547 is now cited in its final version (October 2026). The skill described the 2024 draft, which deprecated only 112-bit algorithms after 2030. The final text deprecates all quantum-vulnerable public-key cryptography after 2030 and disallows it after 2035, and adds the earlier federal dates (key establishment by 31 December 2030, signatures by 31 December 2031).
  - UK NCSC: removed "1 January 2031", which is not on the NCSC page (it says "by 2031"), and added the 2028 milestone. Spain: "first pilots" became "pilots planned" by 31 May 2027, as the CCN roadmap says.
  - Java: hybrid TLS 1.3 key exchange now ships in JDK 27 (JEP 527, September 2026); the skill said it was not available. JDK 25, the current long-term release, does not have it.
  - ML-DSA for JOSE is now RFC 9964 (May 2026); the skill called it work in progress. The hybrid TLS group has an RFC too (RFC 10024).
  - `references/algorithms.md` now says that NIST recommends ML-KEM-768 as the default and names no default for ML-DSA, gives the key and signature sizes from the FIPS tables, and notes that national security systems must use ML-KEM-1024 and ML-DSA-87 (CNSA 2.0).
  - Prioritisation: signatures stay after long-lived secrets, with NIST's caveat that the signature transition is also urgent because it is long. The chat version carries the same sentence.
- semdynamo 1.1.0:
  - METR, February 2026: the skill said METR "called the result outdated". METR's post says its newer data is too unreliable to size the effect, that selection effects probably understate the speedup, and that developers are likely more sped up now. The skill and the chat version now say that, and add METR's May 2026 survey (self-reported 1.4x to 2x, with METR's own caution).
  - He et al.: review load doubled per reviewer, not per person.
  - Added DORA 2025's finding (higher throughput, lower stability unless tests and feedback are strong) to "Checks before ambition".
  - Kohavi, Tang and Xu give the 10 to 20 percent success rate for "some measures" at Bing and Google; the skill now says so.
  - `references/checks-and-signals.md` uses DORA's current metric names (change fail rate, deployment rework rate).
- `scripts/validate.py` now requires `metadata.version` to equal the highest plugin version, so plugins can have different versions.

## [1.0.0] - 2026-12-03

First release, with two skills.

### Added

- **semqcrypt** (post [Eight tech companies want encryption changed now](https://semanalia.com/posts/003-post-quantum-encryption/)): audits a codebase, server config or small organisation for quantum-vulnerable cryptography and plans the migration to ML-KEM, ML-DSA and SLH-DSA, most urgent first. Includes reference files, a chat version, and test results on two sample projects and one question with no code.
- **semdynamo** (post [Can Your Agent Do More Than You Ask?](https://semanalia.com/posts/002-osmani/)): re-plans a roadmap or backlog for AI coding agents by measuring the checks a project has, placing the team on the 2x to 100x ladder and naming the checks to build first. Includes a reference file, a chat version, and test results from two rounds.
- Claude Code marketplace (`.claude-plugin/marketplace.json`) and one plugin manifest per skill.
- Blind with/without tests and a fidelity review against each post, under `evals/`.

### Added later the same day

- `scripts/validate.py` and a GitHub Actions workflow that runs it on every push and pull request.
- `scan_crypto.py` for semqcrypt: lists `file:line` and type of each RSA, ECDSA, ECDH, DH, curve, Ed25519, JWT and SSH-key hit, and never prints keys. Tested against both sample projects.
- A "Do not use for" line, activation phrases and a worked `## Example` in each `SKILL.md`; `license: MIT` in each header.
- A `LICENSE` file in each plugin folder; `$schema`, owner URL and keywords in the marketplace file.
- `examples/` with the prompt and the real answers, with and without the skill.
- `evals/<skill>/trigger_eval.json` (20 queries per skill) and `evals/<skill>/run.md` (steps to repeat the tests).
- `docs/how-we-test.md`, a rewritten `README.md`, `CONTRIBUTING.md`, `SECURITY.md` and a Spanish summary in `i18n/README.es.md`.

### Changed

- Post links point to the English pages (`semanalia.com/posts/...`) everywhere.
