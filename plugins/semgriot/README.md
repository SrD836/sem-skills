<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/covers/semgriot.svg" alt="semgriot: a story that grips and stays true" width="640">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/SrD836/sem-skills/main/assets/skills/semgriot.svg" alt="semgriot: what it does and how it scored with and without the skill" width="560">
</p>

# semgriot

> **Find out why a story loses people in the first seconds and fix it without faking anything.** In a blind test on a new case written after the last edit, answers with the skill passed 12 of 14 checks (Haiku) and 12 of 14 (Sonnet), against 2 and 0 without it. One case, one run per model ([details](https://github.com/SrD836/sem-skills/blob/main/evals/semgriot/README.md)).

**Install:** `/plugin marketplace add SrD836/sem-skills`, then `/plugin install semgriot@sem-skills`. Or [download the zip](https://semanalia.com/skills/semgriot.zip). Other agents: copy `skills/semgriot/` into your skills folder.

**Example.** A 36-second ceramics script has five beats joined by "and then", a setup that is never paid off and a "today only" with no real deadline. The review flags each one, tags how strong the evidence is for every fix and cancels the fake urgency. More in the [worked example](https://github.com/SrD836/sem-skills/blob/main/plugins/semgriot/skills/semgriot/SKILL.md) inside `SKILL.md` and sample inputs in [`examples/`](https://github.com/SrD836/sem-skills/tree/main/plugins/semgriot/skills/semgriot/examples). Source post: [013-tuan-le-addictive-storytelling](https://semanalia.com/posts/013-tuan-le-addictive-storytelling/).

**Does it trigger by itself?** With all 21 plugins loaded and Haiku answering, it was invoked in 3 of 6 runs (2 relevant requests, 3 repetitions each; 0 of 6 before the description was rewritten) and in 0 of 3 runs of 1 near-miss request ([results](https://github.com/SrD836/sem-skills/blob/main/evals/semgriot/trigger_results.json)). If it does not fire, name it: "use the semgriot skill".

Review or build a story that has to hold attention and be shared (a short video script, a thread, a newsletter opening, a pitch) and keep it honest. It checks the five jobs of a gripping story, tags every recommendation with how strong its evidence is, builds a claim ledger, runs a five-test honesty gate, works out what your audience size can really show and sets a test with a stop rule.

From the Semanalia post [Is There Real Science Behind Addictive Storytelling?](https://semanalia.com/posts/013-tuan-le-addictive-storytelling/), which reads and fact-checks Tuan Le's article "A Masterclass On The Psychology Behind Addictive Storytelling". The article says every viral video passes five steps (stop, stay, feel, finish, send) and cites a study for each. The fact-check found that the studies exist and the figures match, that they measure choices and comprehension rather than watching a video, that a story persuades a little on average (r = .17 to .23, about 3% of the differences in belief), that several rules are craft habits and that the headline results are the author's own. This skill turns the sound parts into a procedure and the rest into questions it asks before it advises.

The name comes from the griot, the West African storyteller who also keeps a people's record. The skill asks for the pull of the story and the record behind it.

## What it does

1. **Brief.** Goal, audience, platform, commercial link and the true material you have.
2. **Arithmetic first.** Your own numbers: a claimed result against your average, your audience times its rates, what a 20% lift would add and whether you could tell it from the normal swing.
3. **Stop, stay, feel, finish, send.** The format and the break, one question opened and answered, pictures and the viewer's own life, a beat sheet joined by "but" and "therefore" with every setup paid off, a one-sentence logline and what the sharer gets to say about themselves.
4. **Evidence tags.** Every recommendation is labeled A (meta-analysis), B (one study or theory), C (craft rule) or D (the author's own claim).
5. **Honesty gate.** A claim ledger and five tests (true, disclosed, knowable, exit, benefit), with the red lines: composite or staged moments shown as real, invented testimonials, fake urgency, a question never answered, credentials not held.
6. **Two true hooks** built only from your material, and **a test** that changes one thing, measures what costs the viewer something, and has a review date and a stop rule written as a number.
7. **Checks the source** of any pasted advice: what its author sells and which figures are his own.

## What is in the plugin

| Part | Use |
|---|---|
| `skills/semgriot/SKILL.md` | The method, with the evidence table and the honesty gate on one page. |
| `agents/semgriot-editor.md` | Read-only editor: stop, stay, feel, finish, send, beat by beat. |
| `agents/semgriot-honesty.md` | Read-only checker: claim ledger, five tests, disclosure. |
| `commands/review.md` | `/semgriot:review <file or text> [--commercial] [--review]` runs the whole method and, with `--review`, both agents in parallel. |
| `skills/semgriot/scripts/` | `beats.py` (structure of a beat sheet), `claims.py` (claim ledger and disclosure), `arc_shape.py` (names the arc of your own scores). Plain Python 3, tested with `python test_scripts.py` (17 tests). |
| `skills/semgriot/references/` | `evidence.md`, `ethics.md`, `templates.md`. |

## Before and after

We tested it on three requests (a bike shop with a paid 35-second video, a legal translator whose newsletter opens with an invented story, and a three-person language app planning 18 videos), with Claude Haiku and Claude Sonnet, graded blind on 14 checks per answer, one run per case. Without the skill the models gave sensible general advice: 12 of 42 for Haiku and 17 of 42 for Sonnet. With it they scored 40 and 41 (the raw answers and the scores are in [`evals/semgriot`](https://github.com/SrD836/sem-skills/blob/main/evals/semgriot/run.md)). Read this with care: the 14 checks were written from what the skill promises to do, so the result shows that the models follow the method, not that the resulting video will get more views. One run per cell, so treat the numbers as a sanity check, not a benchmark. A first attempt with a command named like the skill (`commands/semgriot.md`) was discarded, because Claude Code loads the command instead of the skill; those answers are kept in `evals/semgriot/superseded/`.

## Install

**Claude Code**

```
/plugin marketplace add SrD836/sem-skills
/plugin install semgriot@sem-skills
```

**Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `skills/semgriot/` (with its `references/`, `scripts/` and `examples/` folders) into your agent's skills folder.

**ChatGPT, Claude or Gemini in the browser:** use the [chat version](https://github.com/SrD836/sem-skills/blob/main/chat/semgriot.md).

Then ask: "Review my 30-second video script and tell me if I can post it" or run `/semgriot:review script.txt --commercial --review`.

## Limits

- It reviews what you give it. It cannot see your footage, your contract or your analytics, and it asks when a number it needs is missing.
- No study listed in [EVIDENCE.md](EVIDENCE.md) measures how long people watch a short video, loyalty or sales from a story. The skill says so every time someone promises it.
- It does not forecast views. It tells you what your numbers can and cannot show.
- It gives no legal advice. It names the EU and Spanish rules on hidden advertising as examples and says that platform rules and local law decide.
- It does not cover political persuasion, health or money promises, content for children, fake reviews or fake scarcity.
- The scripts are heuristics: they flag what needs a human decision and cannot tell you whether a claim is true.

## Inspired by

- [Superpowers](https://github.com/obra/superpowers) (MIT): skills as ordered phases with a fixed output, and "evidence before assertions" as a rule.
- [grilling and grill-me](https://github.com/mattpocock/skills) by Matt Pocock (MIT): asking the questions that change the answer before giving one.
- Will Storr, *The Science of Storytelling* (2019), and Jonah Berger, *Contagious* (2013): books, not code; nothing was copied from them.

No text or code was copied from these projects.

## Evidence

Every claim and number the skill uses, with the source, how it was read and how strong it is, is in [EVIDENCE.md](EVIDENCE.md).

License: MIT · Author: Semanalia
