# Verdict

The 30 % is unsupported. It isn't refuted either, because you have no measurement it could rest on.

## 1. Does the 30 % hold?

- **There is no baseline.** Your eight data points compare predicted with actual time, both with the agent. Neither says how long the task takes without the agent.
- **What the data does show is optimistic estimates.** You predicted 385 minutes and spent 565, which is 47 % over. Five of eight tasks overran, one by 3× (30 → 90). Three landed on or under. If the 30 % came from estimates like these, treat it with suspicion.
- **Six weeks is a confounded window.** It covers Black Friday, so workload and urgency were unusual.
- **The metric is probably wrong.** PR counts and "time to open a PR" measure activity. They leave out review hours (which land on your 40 h), rework, and bugs found later.

**How to find out (about 6 weeks):**
1. **Pull history first.** For the months before agents, take cycle time per ticket, reverts, hotfixes and bugs reopened. It's cheap and gives a rough baseline.
2. **Randomize low-risk tasks.** For similar tasks with C ≤ 3, flip a coin: agent or no agent. Don't randomize high-risk work.
3. **Log full cost per task.** Include steering, review time by everyone, and rework. Add escaped defects and reverts within 30 days.
4. **Add an understanding check.** A week later, can someone other than the author explain the change?
5. **Be honest about precision.** Aim for about 20 tasks per arm. With spread like yours, you'll get an interval, not a single number. Agree beforehand what result would change your plans.

Tell the CTO: "We don't know yet. In six weeks we'll have a measured range, including review cost and defects."

## 2. Hand, steer or keep

Rule used: **keep by hand** if C ≥ 4 or the task is for learning. **Steer** if C = 3 or F ≥ 4. **Hand over** if C ≤ 2 and V ≤ 2.

| Task | Call | How |
|---|---|---|
| Admin CSS | **Hand** | Sandboxed, V1. Skim review. |
| Email templates | **Hand, with a guard** | Not sandboxed, so allow sends to a test inbox only. Check a rendered preview. |
| CSV exports | **Steer** | C3 with finance as the consumer. A human writes the reconciliation test against known totals first. The agent implements. |
| Search indexing rewrite | **Steer** | F4, so a human owns the design. Write a parity test (old vs new results on a real snapshot) before the agent starts. The reviewer must be able to explain the job afterwards. |
| Analytics SDK | **Keep by hand** | Learning is the point. Use the agent as a tutor *after* someone has tried it themselves. |
| Checkout rounding | **Keep by hand** | C5. A human decides the rounding rules (per line or per order, mode) and writes the tests. Use integer minor units or decimals. The agent can draft tests or act as a second reader. Two reviewers. |

Caveat: I assumed the hours column is person-time you'd spend anyway. About 16 h stays fully human and 17 h is steered. Only about 7 h is genuinely delegated, so the headline saving is modest.

## 3. Cleo's session

Six of her eight replies were "yes", "ok", "continue" or "lgtm". The one real question, "why does this use floats for money?", got "ok" and no follow-up. It was the best question in the session. It was also a cart-totals change, which is close to your C5 rounding bug.

- **Check now.** Re-review that refactor, and see whether float handling there feeds the rounding bug.
- **Treat it as a process failure.** The initial prompt had no spec or tests, and nothing forced anyone to read the diff.
- **Don't blame Cleo.** It's one session.

## 4. Review setup

Your current load: 30 PRs × 25 min = 12.5 h/week if everything gets one careful read. The tiered version below costs about 9 h and puts the attention where the risk is.

| Tier | PRs/week | Process | Time |
|---|---|---|---|
| High | 4 | Two humans, one of whom did not steer the agent. Tests reviewed first. The author explains the change in the PR. | 4 × 2 × 30 min = 4 h |
| Medium | 8 | One careful read. | 8 × 25 min = 3.3 h |
| Low | 18 | CI gates, then a 5-minute skim. | 1.5 h |

- **Risk label:** the task owner sets it from C/V/F. The agent may raise it but never lower it. Anything touching pricing, checkout, payments, auth, migrations or PII is high automatically (CODEOWNERS).
- **Size cap:** a 600-line "low" PR is a contradiction. Over about 300–400 changed lines it gets split or reclassified to at least medium. First check whether it's generated files.
- **Audit the skim:** each week, pick 2 low PRs at random and read them fully (about 50 min). If the audit finds defects, tighten the low tier.
- **Evidence of thinking:** medium and high reviews need one line on what was checked and one question asked. The agent's PR description must list its assumptions and what it did not test. Tests should be shown to fail without the change.
- **Protect people:** cap deep review at about 3 per person per day, rotate reviewers weekly, and limit open agent PRs per person to about 2. Review capacity is your bottleneck, so pull work in rather than letting agents push 30 PRs.

## 5. The Friday ban

- **What the study says:** the Microsoft Research/CMU study (CHI 2025, from memory, so check it before quoting) was a survey of about 300 knowledge workers. It found that higher confidence in AI went with less self-reported critical-thinking effort. That is correlation from self-report, not proof that AI makes people stop thinking.
- **Why a ban doesn't fit:** your actual problem, rubber-stamping, happens on any day of the week. A ban costs roughly a fifth of the week and fixes nothing in the review process.
- **What to say:** "The research is a warning, not a verdict. We're targeting the risk directly with tiered review, by-hand work for high-stakes and learning tasks, and an experiment with a no-agent arm. That arm keeps skills practiced and also gives us data."
- **If the team wants a ritual:** make it optional, or an agent-free half day a week, and run it as a trial with measures.
