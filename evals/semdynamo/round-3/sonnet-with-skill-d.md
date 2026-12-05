# Re-plan of the 24-item backlog for agents

I couldn't see your repo, CI config or git history, so this rests on what you described. Treat the placement below as a guess until someone runs the revert-rate check.

## Where you are

**You're on the 2x rung.** Agents write the code and people review every diff, which is the 2x pattern.

- **What you have:** about 30 unit tests in CI, and a person reviewing each change.
- **Missing for 5x:**
  - a preview environment per change
  - evidence-based review, where the PR shows what was run instead of the reviewer reading every line
  - checks beyond unit tests (end-to-end, visual)
- **Missing for 10x:** flags or staged rollouts, and written success criteria for each item.
- **Revert rate:** not visible. If you don't track it, start now.

**The CTO's one week is a hypothesis, not a plan.** 11 weeks is about 55 working days. Dividing by 30 gives about 2 days, so "one week" is roughly an 11x cut. Published measurements are far below that:
- A study of 802 developers (He et al., 2026) took ten months to double pull requests, and review load per reviewer doubled too.
- METR found experienced developers 19% slower while they believed they were faster. Its later data was too unreliable to size the effect.
- DORA 2025 links AI adoption to higher throughput and lower delivery stability when tests and feedback loops are weak.

With no staging, no flags and 30 unit tests, the limit is checking, not typing. Six people hand-reviewing about 24 PRs, most of them large and several touching payments and login, is the ceiling.

## Plan table

| Item | Old estimate | Divided by 30 | What blocks it | Pile | Start today? |
|---|---|---|---|---|---|
| Stripe invoices | 3 wks | about half a day | Money, and nothing to verify against without staging | Verification | Yes: build a Stripe test-mode end-to-end check first, then let the agent build |
| SSO for 2 customers | 2 wks | about 1 day of build | The customers' IT teams must configure their identity provider | **Real** (calendar time) | **Yes: send the setup requests today.** Build against a test identity provider meanwhile |
| Mobile layout rewrite | 2 wks | about 1/3 day | No visual check and no preview, so you can't tell if it's right | Verification | After screenshot checks exist. Split it per screen |
| Email templates | 1 wk | about 1/6 day | Copy approval, if any | Mostly inherited | Yes. Low risk and easy to verify |
| Other 20 items | about 3 wks combined | about 0.5 day combined | Unknown | Unknown | Sort them by the risk table below |

The 20 other items add up to about 3 weeks by subtraction. I haven't seen them, so I can't sort them yet.

**Sorting the backlog by risk and ease of checking:**
- **Low risk, easy to verify:** email templates and small UI fixes. Batch them behind CI.
- **Low risk, hard to verify:** screen-by-screen mobile work. Ship small and watch.
- **High risk, easy to verify:** Stripe, once test-mode checks exist. The agent builds it, and a human reviews the evidence.
- **High risk, hard to verify:** SSO and anything touching auth or pricing. Spend human time here.

## Build these checks first

1. **CI on every agent branch:** tests, lint and type check, required before merge. This is probably already in your CI config. Confirm it covers agent PRs.
2. **End-to-end test of the core booking flow** (book, pay in Stripe test mode, cancel), kept in `e2e/`. It catches the failures 30 unit tests can't, and the Stripe work depends on it.
3. **Per-PR preview, or the smallest version of one:** a seeded local or containerized app the reviewer can run, with a screenshot in the PR. With no staging, this is your biggest gap. For a team of 6, a full preview platform may cost more than it saves. Seeded local runs plus screenshots are my estimate of the cheapest option worth having.
4. **Visual screenshots at 3 widths** for the mobile rewrite, run in CI. Without these, the rewrite can't be checked.
5. **A minimal flag:** a config table or env var per feature or per customer (`config/flags.ts`). It lets you merge SSO and invoices dark and turn them on for one customer first.

## Experiments

| Decision | Cheapest test | Metric | Threshold (set before) | Kill date |
|---|---|---|---|---|
| Can agents take 5x on your setup? | Run email templates plus 4 to 5 small items through checks 1 to 3 | Revert rate, % merged without edits, review minutes per PR | Revert rate under 10% (my starting guess), review time not rising | End of week 2. If missed, go back to 2x and fix checks |
| Does Stripe invoicing work? | Ship dark and enable for one internal account, then one customer | Invoice mismatches vs Stripe dashboard | Zero mismatches over a set number of invoices | Date set at launch |
| Does the mobile rewrite hold? | One screen at a time behind a flag | Screenshot diffs, mobile bounce rate | No regressions on desktop | Per screen |

Most experiments fail. Published rates are about one in three ideas moving the metric at Microsoft, and 10 to 20% for some measures at Bing and Google. Killing one on time counts as success.

## Stop doing

- **A big-bang mobile rewrite.** It's expensive to keep and hard to review as one change. Replace it with per-screen changes. The cost of keeping it is a huge diff nobody can verify.
- **Reviewing every change the same way.** Put human time on Stripe and SSO, and let checks carry the email and UI items.
- **Telling customers or the CTO a date.** SSO depends on two outside IT teams, so commit only to when you send the requests.
- **Anything in the other 20 items that fails "would we plan this today?"** Cheap to build is not cheap to keep. Each feature adds support load, docs and security surface. I'd cut or defer any that can't name a user or a metric.

## Signals to watch

- **Revert rate:** the ratio `git log --oneline --grep=^Revert | wc -l` over merged PRs, plus fixes within 7 days of a merge. It has no number yet. Collect it this week.
- **Review minutes per PR** and **% of agent PRs merged without edits.**
- **Rule:** add a zero only as fast as the checks keep up. If the revert rate climbs after you raise the target, go back one rung and build the missing checks.

**First `IMPOSSIBLE.md` entries** (task, context, the check that fails):
- SSO against the customers' real identity providers. It can't be verified until their IT teams finish setup.
- Mobile layout "looks right" on real devices. Screenshots only cover what you capture.
- Stripe in live mode. Test mode can't prove tax or payout behavior.

Re-run these when a new model arrives, with better input and better checks.

## Open questions

- What are the other 20 items, and which touch money, auth or customer data?
- Do the 30 tests cover booking and payment, or just utilities? Does CI run on every branch?
- What are your merge and revert counts for the last 3 months?
- Does Stripe have test-mode keys and webhook replay set up?
- Who approves the email copy, and does either SSO customer have a deadline?

The first experiment is the email templates and 4 to 5 small items through checks 1 to 3. The check that decides it is the revert rate and review time after 2 weeks.
