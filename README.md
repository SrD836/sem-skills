<p align="center">
  <img src="assets/logo.svg" alt="Semanalia" width="360">
</p>

<p align="center">
  <img src="assets/hero.svg" alt="Semanalia skills. Read it. Check it. Install it." width="100%">
</p>

# Semanalia skills: tested Claude skills for Claude Code and other agents

A free library of Claude skills (Agent Skills in the `SKILL.md` format) for Claude Code, Codex, Cursor and Gemini CLI, one for each [Semanalia](https://semanalia.com) post. Each skill is a short procedure your assistant follows on a real job (audit a project, test a plan, review advice), with blind-graded tests that show whether it beats the same model without it, and a file of sources for every claim it makes.

![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Skills: 21](https://img.shields.io/badge/skills-21-7ee787)
![Tested with Claude Haiku & Sonnet](https://img.shields.io/badge/tested%20with-Claude%20Haiku%20%26%20Sonnet-e3b341)

## Install

One line, in a terminal (swap `semqcrypt` for any skill below):

```
claude plugin marketplace add SrD836/sem-skills && claude plugin install semqcrypt@sem-skills
```

Or inside Claude Code, one command at a time:

```
/plugin marketplace add SrD836/sem-skills
/plugin install semqcrypt@sem-skills
```

- **Codex, Cursor, Gemini CLI or any agent that reads `SKILL.md`:** copy `plugins/<skill>/skills/<skill>/` (with its `references/` and `scripts/` folders) into your agent's skills folder. Each skill also has a zip at `https://semanalia.com/skills/<skill>.zip`.
- **ChatGPT, Claude or Gemini in the browser:** open `chat/<skill>.md`, copy the text and paste it at the start of a conversation.

Pin a version with a tag once one is published: `claude plugin marketplace add SrD836/sem-skills@v1.7.0`.

## Which Claude skill should I use?

Pick by the job. Each name links to the skill's page, with install, trigger phrases and test result.

**Coding agents and AI at work**
- Re-plan a roadmap or estimate for AI coding agents from the checks your project really has: [semdynamo](https://semanalia.com/skills/semdynamo/)
- Decide which tasks to hand to an AI agent and which to keep: [semmetis](https://semanalia.com/skills/semmetis/)
- Set what an agent may do alone, and audit its permissions: [semtessera](https://semanalia.com/skills/semtessera/)
- Turn a job you repeat with an agent into a written setup (brief, memory, skill, pass/fail test): [semscribe](https://semanalia.com/skills/semscribe/)
- Trim long agent instructions without losing what matters: [semoccam](https://semanalia.com/skills/semoccam/)
- Audit and prune what an agent remembers: [semlethe](https://semanalia.com/skills/semlethe/)
- Run the knowledge loop of a team of agents on a recurring job: [semvarro](https://semanalia.com/skills/semvarro/)
- Compare several AI models and find what all of them missed: [semparallax](https://semanalia.com/skills/semparallax/)

**Security**
- Find quantum-vulnerable cryptography (RSA, elliptic curves) and plan the migration: [semqcrypt](https://semanalia.com/skills/semqcrypt/)

**Business**
- Check how exposed a SaaS or subscription business is to AI: [semhall](https://semanalia.com/skills/semhall/)
- Choose between selling a robot or agent, charging per job, or running the service: [semagora](https://semanalia.com/skills/semagora/)

**Writing, learning and audience**
- Write to find out what you think before you ask a model: [semtabula](https://semanalia.com/skills/semtabula/)
- Review a story, script or thread so it holds attention and stays honest: [semgriot](https://semanalia.com/skills/semgriot/)
- Review audience-growth tactics built on cognitive biases: [semcicero](https://semanalia.com/skills/semcicero/)
- Plan a week of posting on X against what its open-source ranking code says: [semcadence](https://semanalia.com/skills/semcadence/)
- Learn a skill by being corrected instead of watching tutorials: [semelenchus](https://semanalia.com/skills/semelenchus/)

**Career, plans and routines**
- Test a career move driven by fear of AI: [semtiller](https://semanalia.com/skills/semtiller/)
- Plan a change of direction with a test before the jump: [semjanus](https://semanalia.com/skills/semjanus/)
- Turn your values into a weekly plan: [sempolaris](https://semanalia.com/skills/sempolaris/)
- Protect a daily block of focused time, or test a viral routine: [semwalden](https://semanalia.com/skills/semwalden/)
- Decide what to maintain and what to let rot: [sembosun](https://semanalia.com/skills/sembosun/)

## The skills

Technical skills turn a method or a warning into a working procedure for coding agents. Thinking skills give your assistant a way of reasoning taken from the post, with the limits we found when we checked it. Measured results are scores out of the number of checks, with the same model without the skill in brackets. Read them with the limits below.

<!-- skills-table:start -->
| Skill | What it does | Measured (with vs without) | Links |
|---|---|---|---|
| [semagora](plugins/semagora) | Decide whether to sell a robot or AI agent, charge per completed job, or run the service yourself, by cost per completed job and who carries the volume risk. | Haiku 12 of 14 (6 without), Sonnet 14 of 14 (6 without)<br>round 3, independent<br>Trigger: 6 of 6 fired, 0 of 3 false<br>[details](evals/semagora) | [page](https://semanalia.com/skills/semagora/) · [post](https://semanalia.com/posts/022-sell-the-robot-or-the-job/) |
| [sembosun](plugins/sembosun) | Turn what you have to keep up (projects, routines, a business, friendships, AI agents) into a one-page maintenance sheet that says what to maintain, what to let rot, and the smallest dose of upkeep. | Haiku 12 of 14 (4 without), Sonnet 14 of 14 (3 without)<br>round 5, independent<br>Trigger: 5 of 6 fired, 0 of 3 false<br>[details](evals/sembosun) | [page](https://semanalia.com/skills/sembosun/) · [post](https://semanalia.com/posts/014-assume-entropy/) |
| [semcadence](plugins/semcadence) | Plan a week of posting on X and check growth advice against what X's published For You code says. | Haiku 13 of 15 (5 without), Sonnet 15 of 15 (5 without)<br>round 4, independent<br>Trigger: 6 of 6 fired, 0 of 3 false<br>[details](evals/semcadence) | [page](https://semanalia.com/skills/semcadence/) · [post](https://semanalia.com/posts/010-growing-on-x-open-code/) |
| [semcicero](plugins/semcicero) | Review or build a plan to win an audience with cognitive biases (negativity, framing, visible effort, a real mistake, in-group jokes) and keep it honest. | Haiku 10 of 14 (7 without), Sonnet 13 of 14 (7 without)<br>round 3, independent<br>Trigger: 5 of 6 fired, 0 of 3 false<br>[details](evals/semcicero) | [page](https://semanalia.com/skills/semcicero/) · [post](https://semanalia.com/posts/008-tuan-le-cognitive-biases/) |
| [semdynamo](plugins/semdynamo) | Re-plan a roadmap, backlog or estimate for AI coding agents by measuring the checks a project really has (tests, CI, previews, flags, revert history). | Haiku 14 of 16 (6 without), Sonnet 16 of 16 (6 without)<br>round 3, independent<br>Trigger: 6 of 6 fired, 0 of 3 false<br>[details](evals/semdynamo) | [page](https://semanalia.com/skills/semdynamo/) · [post](https://semanalia.com/posts/002-osmani/) |
| [semelenchus](plugins/semelenchus) | Plan and run learning a skill by being corrected instead of by watching, with a tutor, an examiner and a reviewer. | Haiku 11 of 14 (2 without), Sonnet 13 of 14 (2 without)<br>round 3, independent<br>Trigger: 2 of 6 fired, 0 of 3 false<br>[details](evals/semelenchus) | [page](https://semanalia.com/skills/semelenchus/) · [post](https://semanalia.com/posts/011-learn-fast-get-corrected/) |
| [semgriot](plugins/semgriot) | Review or build a story that has to hold attention and be shared (video script, thread, newsletter opening, pitch, talk) and keep it honest. | Haiku 12 of 14 (2 without), Sonnet 12 of 14 (0 without)<br>round 2, independent<br>Trigger: 3 of 6 fired, 0 of 3 false<br>[details](evals/semgriot) | [page](https://semanalia.com/skills/semgriot/) · [post](https://semanalia.com/posts/013-tuan-le-addictive-storytelling/) |
| [semhall](plugins/semhall) | Audit how exposed a software or subscription business is to AI and write a one-page exposure sheet with numbers. | Haiku 42 of 56 (4 without), Sonnet 46 of 56 (8 without)<br>round 2, not independent<br>Trigger: 1 of 2 fired, 0 of 1 false<br>[details](evals/semhall) | [page](https://semanalia.com/skills/semhall/) · [post](https://semanalia.com/posts/012-software-starving-to-death/) |
| [semjanus](plugins/semjanus) | Think through a change of direction or a stuck habit without hype: what you did versus what you say, then one goal and a review plan. | Haiku 26 of 32 (11 without), Sonnet 27 of 32 (12 without)<br>round 3, not independent<br>Trigger: 2 of 2 fired, 0 of 1 false<br>[details](evals/semjanus) | [page](https://semanalia.com/skills/semjanus/) · [post](https://semanalia.com/posts/004-dan-koe/) |
| [semlethe](plugins/semlethe) | Decide what an AI agent's memory keeps, prunes and consolidates, and audit a messy memory store. | Haiku 35 of 42 (25 without), Sonnet 40 of 42 (27 without)<br>round 1, not independent<br>Trigger: 2 of 2 fired, 0 of 1 false<br>[details](evals/semlethe) | [page](https://semanalia.com/skills/semlethe/) · [post](https://semanalia.com/posts/016-agent-memory-dreaming/) |
| [semmetis](plugins/semmetis) | Decide which work to hand to an AI agent, which to keep by hand and which approvals to read for real. | Haiku 35 of 42 (8 without), Sonnet 41 of 42 (10 without)<br>round 3, not independent<br>Trigger: 2 of 2 fired, 0 of 1 false<br>[details](evals/semmetis) | [page](https://semanalia.com/skills/semmetis/) · [post](https://semanalia.com/posts/024-resisting-cognitive-surrender/) |
| [semoccam](plugins/semoccam) | Cut an AI agent's instructions, tools and context down to what the model still needs, and prove each cut with a test. | Haiku 32 of 42 (14 without), Sonnet 38 of 42 (14 without)<br>round 2, not independent<br>Trigger: 2 of 2 fired, 0 of 1 false<br>[details](evals/semoccam) | [page](https://semanalia.com/skills/semoccam/) · [post](https://semanalia.com/posts/020-habits-gemini-4-neon/) |
| [semparallax](plugins/semparallax) | Check an answer that several AI models agree on by measuring what they were all missing. | Haiku 40 of 42 (22 without), Sonnet 42 of 42 (24 without)<br>round 1, not independent<br>Trigger: 1 of 2 fired, 0 of 1 false<br>[details](evals/semparallax) | [page](https://semanalia.com/skills/semparallax/) · [post](https://semanalia.com/posts/027-same-advice/) |
| [sempolaris](plugins/sempolaris) | Turn what someone values into a few weekly rules and a Sunday check, then repair the plan when the week breaks. | Haiku 34 of 42 (23 without), Sonnet 39 of 42 (21 without)<br>round 1, not independent<br>Trigger: 1 of 2 fired, 0 of 1 false<br>[details](evals/sempolaris) | [page](https://semanalia.com/skills/sempolaris/) · [post](https://semanalia.com/posts/026-goals-or-values/) |
| [semqcrypt](plugins/semqcrypt) | Audit code, server config or a small organisation for quantum-vulnerable cryptography (RSA, elliptic curves, Diffie-Hellman) and produce a prioritised post-quantum migration plan. | Haiku 8 of 8 (6 without), Sonnet 8 of 8 (6 without)<br>round 3, independent<br>Trigger: 2 of 2 fired, 0 of 1 false<br>[details](evals/semqcrypt) | [page](https://semanalia.com/skills/semqcrypt/) · [post](https://semanalia.com/posts/003-post-quantum-encryption/) |
| [semscribe](plugins/semscribe) | Turn one job you repeat with an AI agent into a written setup (brief, short memory folder, one-page skill, pass/fail test) and score changes with their noise, so you can tell a real gain from luck. | Haiku 5 of 8 (3 without), Sonnet 8 of 8 (3 without)<br>round 2, independent<br>Trigger: 0 of 2 fired, 0 of 1 false<br>[details](evals/semscribe) | [page](https://semanalia.com/skills/semscribe/) · [post](https://semanalia.com/posts/007-dangerously-good-ai-agents/) |
| [semtabula](plugins/semtabula) | Turn a fuzzy idea or an undecided question into a clear text by writing: you are the author, agents interview, check and review. | Haiku 7 of 8 (2 without), Sonnet 8 of 8 (2 without)<br>round 3, independent<br>Trigger: 1 of 2 fired, 0 of 1 false<br>[details](evals/semtabula) | [page](https://semanalia.com/skills/semtabula/) · [post](https://semanalia.com/posts/025-writing-to-think/) |
| [semtessera](plugins/semtessera) | Decide what an AI agent may do alone and what needs a human, one action at a time: tier each action, check the lethal trifecta (private data, untrusted text, a way out), set controls and write a one-page charter. | Haiku 8 of 8 (4 without), Sonnet 8 of 8 (5 without)<br>round 2, independent<br>Trigger: 1 of 2 fired, 0 of 1 false<br>[details](evals/semtessera) | [page](https://semanalia.com/skills/semtessera/) · [post](https://semanalia.com/posts/021-automate-anything-with-agents/) |
| [semtiller](plugins/semtiller) | Review a career or income decision driven by fear of AI taking your job: check the numbers, ask how many people fail, see who sells what, and design a cheap time-boxed test with a stop rule. | Haiku 8 of 8 (4 without), Sonnet 8 of 8 (3 without)<br>round 2, independent<br>Trigger: 2 of 2 fired, 0 of 1 false<br>[details](evals/semtiller) | [page](https://semanalia.com/skills/semtiller/) · [post](https://semanalia.com/posts/006-hussain-ibarra/) |
| [semvarro](plugins/semvarro) | Design, audit and run the knowledge loop of a team of AI agents doing a recurring company job: sort what they know, give them a flag tool for gaps, and have a curator agent fix them in small reviewed changes. | Haiku 8 of 8 (3 without), Sonnet 8 of 8 (4 without)<br>round 3, independent<br>Trigger: 2 of 2 fired, 0 of 1 false<br>[details](evals/semvarro) | [page](https://semanalia.com/skills/semvarro/) · [post](https://semanalia.com/posts/015-knowledge-factory/) |
| [semwalden](plugins/semwalden) | Test a plan to protect a daily block of focused time for your own project, or a viral routine you might copy ("5am club"): price the hour, pick one project, set a four-week test with a stop rule. | Haiku 6 of 8 (2 without), Sonnet 7 of 8 (2 without)<br>round 3, independent<br>Trigger: 2 of 2 fired, 0 of 1 false<br>[details](evals/semwalden) | [page](https://semanalia.com/skills/semwalden/) · [post](https://semanalia.com/posts/005-dan-koe-deep-work/) |
<!-- skills-table:end -->

## What is inside a skill

```
plugins/<skill>/
  .claude-plugin/plugin.json      name, version, links
  README.md                       what it does, install, an example, limits
  EVIDENCE.md                     every claim, number and rule, next to its source and the date it was opened
  skills/<skill>/SKILL.md         when to use it, the method, a worked example, edge cases
  skills/<skill>/references/      facts the skill reads only when it needs them
  skills/<skill>/scripts/         optional helpers, standard library only
  commands/ and agents/           optional, named after the job and never after the skill
evals/<skill>/                    cases, criteria, raw answers, scores, trigger queries and results
chat/<skill>.md                   paste-in version for chat assistants
```

The `SKILL.md` opens with when to use it and when not to, so the assistant does not reach for it on the wrong job. New to skills? [What is a Claude skill?](https://semanalia.com/what-is-a-claude-skill/)

## How we test

<p align="center">
  <img src="assets/how-it-works.svg" alt="How a skill is made and tested: read the post, contrast it, write the skill, test with and without, grade blind, publish the evidence." width="100%">
</p>

Three checks, because a skill can fail in three ways ([the full method](docs/how-we-test.md)):

1. **Does the assistant find it?** `scripts/run_trigger.py` sends plain requests to Claude Haiku with all the skills loaded at once and counts how often the right one fires, and how often a similar request fires it by mistake.
2. **Is the work better with it?** `scripts/run_eval.py` runs three requests with and without the skill on Claude Haiku and Claude Sonnet. A separate grader scores the answers blind, against the real sample files.
3. **Does it say what the post says?** A reviewer lists the actionable ideas in the post and checks that the skill covers them.

Every score in the table comes from an `evals/<skill>/results.json`, and the raw answers sit next to it. Testing shows whether a skill follows its own procedure; the facts in that procedure are checked separately in each `EVIDENCE.md`, using primary sources: standards and official guidance, peer-reviewed papers and industry data with a published method.

## Limits

- One run per case, about three cases per skill, graded by models, tested only with Claude models. Read the scores as a sanity check, not as a benchmark.
- We wrote the skills and the criteria, which favours the skill. Rounds that followed an edit made after reading earlier answers on the same cases are marked "not independent" in the table.
- A skill judges what is in the files you give it. Dates, versions and thresholds change; the reference files carry their dates.
- All skills are planning aids. They find leads and propose an order. You decide and verify. None is a security certification or a guarantee.

Per-skill notes: [docs/limits.md](docs/limits.md). Side-by-side examples: [docs/before-and-after.md](docs/before-and-after.md).

## FAQ

**Do the skills work outside Claude Code?** The `SKILL.md` files are plain Markdown that Codex, Cursor and Gemini CLI can read, and the chat versions run in any assistant. We tested only with Claude Haiku and Sonnet, so treat other agents as untested.

**Do they send my code anywhere?** No. A skill is text your own assistant reads, with no telemetry. The helper scripts run on your machine, read the files you point them at and print a result. See [SECURITY.md](SECURITY.md).

**Can I change a skill for my team?** Yes, the license is MIT. Copy the folder, edit `SKILL.md` and keep the copyright notice.

## Contributing

Bug reports and corrections are welcome, especially a case where a skill gave a wrong or unsafe answer. Read [CONTRIBUTING.md](CONTRIBUTING.md), start a new skill with `python scripts/new_skill.py semname`, and run `python scripts/validate.py` before you open a pull request. History: [CHANGELOG](CHANGELOG.md). Spanish summary: [i18n/README.es.md](i18n/README.es.md).

## License

MIT, see [LICENSE](LICENSE). Author: Semanalia.
