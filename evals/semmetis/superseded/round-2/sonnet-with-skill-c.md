**Scripts:** `triage.py`, `rubber_stamp.py` and `review_sample.py` did not run, because I was denied access to the skill folder. I did all the arithmetic by hand with the skill's rules. I also could not open `evidence.md`.

## 1. Verdict
Triage: 5 kinds of work: 1 by hand, 1 drive, 2 delegate with gates, 1 delegate. Hours Sam must hold: 10 + 8 = 18 of 5 hours = 360 %. That is far over capacity. The hours column is what a person would spend doing the work, so I use it as a proxy.

Alarm: Sam's last 10 replies are all approvals, a run of 10 starting at reply 1.

## 2. Triage table (your scores)
| Work | C/V/F | Class | Rule | Why |
|---|---|---|---|---|
| Marketing copy | 1/1/1 | DELEGATE | 3 | Sandboxed, cheap to undo |
| Billing | 5/4/4 | BY_HAND | 2 | Costly and hard to check |
| New payment provider | 4/3/3 | DRIVE | 1 | New to you, so learning |
| Dependency bumps | 3/1/2 | DELEGATE_WITH_GATES | 7 | A test proves it |
| Admin tool | 2/2/3 | DELEGATE_WITH_GATES | 7 | F = 3 blocks rule 6 |

The classes are a hypothesis, and I will revise them on a date.

## 3. Alarms
- **Count:** 10 replies, 10 approvals, 0 engaged, so 10 + 0 = 10. The longest run is 10, against a threshold of 5. That threshold is a choice of this skill, not a finding.
- **What it can't tell you:** The count says nothing about whether Sam read what he approved. His replies fit a summary the agents wrote and an approve button.
- **Fix (a, enforced):** "ok" approves only low-risk items. A high-risk merge needs approval on the diff itself, from a human account.
- **Fix (b, forces a decision):** The summary lists at most 3 decisions, each phrased as a question ("Refund rounding changed in `refunds.py`: keep or revert?"). Sam answers with a choice or a restated sentence, never just "ok".
- **Fix (c, script-generated numbers):** A script writes the summary header, so the agents don't. It shows files touched outside the ticket, protected paths touched, lines changed, tests changed and the 7-day revert count.
- **Fix (d, monthly drill):** Plant a known-bad change in staging and see whether it gets approved. Record the result.
- **Fix (e, restart loop):** If more than 2 agent sessions are needed to fix one breakage, Sam reads the failing path himself.

## 4. Calibration
No log was given. Start one: task, predicted minutes, actual minutes. With fewer than 20 tasks it says nothing about speed.

## 5. Gates and reading plan
**Where humans go:**
- On the ticket's acceptance criteria. Dana can own this for product work.
- On every high-risk diff.
- On the checks themselves.
- On keys and money. Agents get test-mode keys only, and a human holds the live ones.

**Checks agents must not write or edit:**
- A protected test directory under CODEOWNERS, with branch protection.
- CI config.
- The risk labeler. It should be a path rule, not an agent: `billing/`, `payments/`, migrations, auth and lockfiles are always high risk.
- The billing property tests: refund ≤ paid, totals reconcile, idempotent retries, rounding.

The reviewer agent runs on a different model with different instructions. It is a lint, not a check. The same model reviewing itself is not independent, and neither is an agent's "tests pass".

| Task | Deterministic check | Metric Sam reads | Rollback | Owner |
|---|---|---|---|---|
| Marketing | Link checker, banned-claims lint | Page error rate | Revert commit | Dana |
| Dependency bumps | Existing suite, with the PR failing if it edits tests, plus lockfile and audit diff | Error rate after deploy | Revert | Sam |
| Admin tool | Human-owned smoke tests, types | Admin error rate | Feature flag | Sam |
| Billing (hand) | Human-written property tests | Invoice totals vs provider ledger | Revert | Sam (no backup yet) |
| Payment provider (drive) | Contract tests written from provider docs, test mode only | Sandbox vs ledger diff | Flag off | Sam |

**Reading plan for last week's 30 changes.** Reading all 30 at 30 minutes each is 15 hours, three times Sam's 5.

| Read | Hours |
|---|---|
| 5 high-risk changes × 0.5 | 2.5 |
| The 450-line change (0.5 is a floor, and I'd ask for it to be split) | 0.5 |
| 2 of 9 medium changes, drawn with a written seed | 1.0 |
| Daily skim, about 10 minutes × 5 (my estimate) | 0.8 |
| **Total** | **4.8 of 5** |

This leaves nothing for ticket review or hand work. It also leaves 7 medium and 15 low changes with no human read, which is a gap you accept on purpose.

To make room, cap high-risk merges per week, hold billing changes until a second reader exists, or split large changes. The reverts show 9 of 120 changes (7.5 %), and 3 of those 9 were billing. That counts only the errors that got caught.

## 6. Drive and by hand
- **Billing, by hand:** Sam writes or fully reads the core logic. Agents may draft, but a person decides.
- **Payment provider, drive:** Sam picks each step. The agent explains every new flag and API call. Sam must be able to say what a failed webhook does.
- **Over capacity:** Delay the payment integration, and add a second billing reader. 18 hours against 5 can't be fixed by process.
- **Hand floor:** 1 hour a week of real billing work with no agent. This is a hypothesis, and nobody has measured the dose. Review on 4 January and 4 March 2027.

## 7. Claims
**Dana's claim is not supported for your setup.**
- **Source not verified:** I could not verify the Wharton "25 points" figure or its sample size.
- **Wrong comparison:** Even if it is real, it concerns people helped by AI. Your reviewer is the same model as the coder with a similar prompt, so it is likely to share the coder's blind spots. No study I know of measures that.
- **Your own data:** 9 reverts in 120 merges, with no human gate on most of them, is evidence against "as good as human review".
- **Also not measured:** No study gives the right approval threshold or hand-work dose.

## 8. Limits
I saw no tickets, diffs, review logs or the real summary format. Anthropic made Claude, and the essay's author works at an AI lab.

I have not run the delegation sheet through `semmetis-reviewer`. Say if you want that done on a different model.
