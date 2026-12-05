<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/covers/semcadence.svg" alt="semcadence: read the code before you copy the hack" width="760">
</p>
<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semcadence.svg" alt="semcadence: what it does and how it scored with and without the skill" width="560">
</p>

# semcadence

> **Plan a week of posting on X that fits your real hours, and check growth advice against what X's published code says.** In a blind test on a new case written after the last edit, answers with the skill passed 13 of 15 checks (Haiku) and 15 of 15 (Sonnet), against 5 and 5 without it. One case, one run per model ([details](https://github.com/SrD836/sem-skills/blob/main/evals/semcadence/README.md)).

**Install:** `/plugin marketplace add SrD836/sem-skills`, then `/plugin install semcadence@sem-skills`. Or [download the zip](https://semanalia.com/skills/semcadence.zip). Other agents: copy `skills/semcadence/` into your skills folder.

**Example.** With 5 hours a week and a thread saying "one block cancels 300 likes", the claim comes back as contradicted (weights multiply predicted probabilities, not counts), "never put links in a post" as not found, and the week plan adds up to 300 of 300 minutes. More in the [worked example](https://github.com/SrD836/sem-skills/blob/main/plugins/semcadence/skills/semcadence/SKILL.md) inside `SKILL.md` and a [full real run](https://github.com/SrD836/sem-skills/blob/main/examples/semcadence/real-case.md). Source post: [010-growing-on-x-open-code](https://semanalia.com/posts/010-growing-on-x-open-code/).

**Does it trigger by itself?** With all 21 plugins loaded and Haiku answering, it was invoked in 6 of 6 runs (2 relevant requests, 3 repetitions each; 4 of 6 before the description was rewritten) and in 0 of 3 runs of 1 near-miss request ([results](https://github.com/SrD836/sem-skills/blob/main/evals/semcadence/trigger_results.json)). If it does not fire, name it: "use the semcadence skill".

Plan a week of posting on X from what X's published code says, and check growth advice before you copy it. It judges each claim ("one report cancels 468 likes", "4 posts a day gets a penalty", "post at 8am") as in the code, partly, contradicted, not found or impossible to check; ranks your own posts by bookmarks per view; picks one pillar idea and tests it small; packages it; builds a week inside the hours you really have; and sets a four-week test with a stop rule written as a number.

From the Semanalia post [Is X's Open Code the Key to Growing There?](https://semanalia.com/posts/010-growing-on-x-open-code/), which reads and fact-checks Stanley's article "Growing on X isn't hard. It's misunderstood." (115,500 views). The fact-check found that the repository exists and is updated almost daily, that the 48-hour window and most weights match, that one figure had already moved and another was dated wrong, and that the most repeated reading of the weights (one report cancels 468 likes) is one X's own code calls incorrect. This skill turns the parts that hold into a routine and the rest into a table of verdicts.

The name is the rhythm of a week (cadence) with the "sem" of the series.

## What it does
1. **Triages the claims** against dated evidence, with the line that supports each verdict.
2. **Ranks your posts** by 100 x bookmarks / views, flags low-view posts and names a clear loser.
3. **Picks one pillar idea** (an Article or a numbered teaching video) and tests it first as a short post, with the success bar written in advance.
4. **Packages it**: 8 to 10 titles from six templates, one cover idea, three first lines that keep the title's promise.
5. **Checks each post before publishing**: who would send it to a friend, would a reader reach the end, could the title feel like bait. Quotes must add a number, an example or a disagreement.
6. **Builds the week** in minutes that add up to your hours. With under 4 hours the pillar piece takes two weeks.
7. **Sets a four-week test** with inputs to count, a review date and a stop rule as a number.

## What is in the plugin
| Part | What |
|---|---|
| `skills/semcadence/SKILL.md` | The method, ground rules, output format and edge cases. |
| `skills/semcadence/references/` | `evidence.md` and `evidence.json` (every fact with its date), `claim-triage.md` (18 common claims with ready wording), `titles-and-hooks.md`, `worksheets.md`, `edge-cases.md`. |
| `skills/semcadence/scripts/` | Five Python scripts, standard library only: `claim_check.py`, `rank_posts.py`, `week_plan.py`, `draft_check.py`, `test_review.py`, plus `selftest.py` (23 checks, all pass). |
| `agents/semcadence-reviewer.md` | Optional second check of a finished plan: arithmetic, hours, promises, copying, quotes, test. Read-only. |
| `agents/semcadence-claim-checker.md` | Optional fast fact-check of pasted advice. Read-only. |
| `commands/plan-week.md` | `/semcadence:plan-week 5 posts.csv`: runs the skill on your hours and posts and hands the result to the reviewer. |

## Before and after
We tested it on three requests (a freelance designer with 8 posts of data and a thread of "algorithm hacks", a solo founder who schedules 30 posts on Sundays and has a newsletter's claims to check, and a hobby photographer who wants to copy a viral thread and quote with "True"), with Claude Haiku and Claude Sonnet, graded blind on 15 checks per answer, one run per case. Without the skill the models gave sensible general advice but missed the dated facts, the 48-hour window, the sums and the stop rule: 17 of 45 for Haiku and 20 of 45 for Sonnet. With it they scored 41 and 45 (the table, the raw answers and the scores are in [`evals/semcadence`](https://github.com/SrD836/sem-skills/blob/main/evals/semcadence/criteria.md)).
Two things to know. First, an earlier set of runs scored badly because the plugin had a command with the same name as the skill, which Claude Code loads instead of the skill; those runs were set aside in `evals/semcadence/superseded/` and the command was renamed. Second, the skill was edited between early runs and the final one, so the final round is not independent evidence, and one grader note (answer K8-B) reads as an uncertain score. One Haiku answer lost a point for naming the skill's scripts in its reply. One run per cell, so treat the numbers as a sanity check, not a benchmark. The trigger test (20 queries) is written and has not been run.

## Install
**Claude Code**
```
/plugin marketplace add SrD836/sem-skills
/plugin install semcadence@sem-skills
```
Then ask: "Here are my last 20 posts and I have 3 hours a week. Plan my week on X" or "Is this thread about the X algorithm true?" Or run `/semcadence:plan-week 3 posts.csv`.

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semcadence/` (with `references/` and `scripts/`) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semcadence.md).

**The scripts on their own** (Python 3, no installs):
```
python skills/semcadence/scripts/rank_posts.py posts.csv --min-views 500
python skills/semcadence/scripts/claim_check.py --text "One report cancels 468 likes"
python skills/semcadence/scripts/week_plan.py --hours 5
python skills/semcadence/scripts/draft_check.py --kind quote --text "True"
python skills/semcadence/scripts/test_review.py log.csv
python skills/semcadence/scripts/selftest.py
```

## Limits
- It cannot see your account, your audience or X's live settings. The facts are the published code on the dates in the evidence file, and X changes it every few days: a weight is a snapshot, the direction is what lasts.
- "Not found" means a keyword search of the code found nothing, not that nothing exists. Some files are not published, and hashtags, links and paid check marks were not searched.
- It does not say why a post spread, forecast followers, views or income, or help with bought engagement, paid ads or political messaging.
- Bookmarks per view is a signal for choosing, not a goal, and a ratio from under about 500 views can be luck.
- It is a planning aid. A plan is a hypothesis you test for four weeks with your own numbers.

## Inspired by
- [x-algorithm](https://github.com/xai-org/x-algorithm) by X (Apache-2.0): the facts come from reading its README, `param.rs` history and docs, not from its code being reused.
- [Superpowers](https://github.com/obra/superpowers) (MIT): skills as ordered phases with a fixed output, and "evidence before assertions" as a rule (its verification-before-completion skill).
- [grilling and grill-me](https://github.com/mattpocock/skills) by Matt Pocock (MIT): asking only the questions that change the plan.
No text or code was copied from these projects.

## Evidence
Every fact and figure the skill uses, with its source and the date it was read, is in [EVIDENCE.md](EVIDENCE.md).

## Sources
Stanley (@stanleybystan), "Growing on X isn't hard. It's misunderstood." (X, 2 December 2026); X, repository xai-org/x-algorithm (README, `home-mixer/params/param.rs` and its history, `docs/BIDIRECTIONAL_BOOST_CHANGE.md`), read 4 December 2026; Wu and Huberman (2007); Barasch and Berger (2014); Baumeister and others (2001); Salganik, Dodds and Watts (2006); Lindgaard and others (2006).

License: MIT · Author: Semanalia
