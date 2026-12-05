# Re-planning the backlog for agents

Agents will shorten this, but not to one week. Your 11-week estimate is mostly human-paced work: writing code, reviewing it, testing it, and waiting on other people. Agents compress the writing. They don't compress review capacity, external dependencies, or the testing you have to do before trusting agent output. My rough estimate is **4 to 6 weeks of elapsed time**, with SSO on its own track. These numbers are judgment, not measured, so validate them with a one-week pilot.

I can see only four of the 24 items, so the plan below covers those and gives you a way to classify the rest.

## Step 0: Prerequisites (week 1, before agents touch risky code)

Agents with 30 tests and no staging will ship bugs fast, and your reviewers will absorb the cost.

- **Tests on the risky paths first.** Cover booking, auth, and payment flows. Have the agent write tests before implementation, and review the tests as carefully as the code.
- **Preview deploy per PR.** A cheap preview environment is enough. It's the staging substitute that lets you check a change without a full environment.
- **A minimal feature flag.** A config table or environment variable is enough. Flags let you merge half-finished work and turn it on for one customer, which SSO needs.
- **PR rules.** Keep agent PRs small, under about 400 lines, one concern each. Use a PR template with a checklist: tests added, flag used, preview checked, risk area named.
- **Start external work today.** Send the SSO setup guide to the two customers' IT teams. Create the Stripe test account and webhook setup.

## Step 1: Classify each item

Tag every backlog item on these axes:

| Axis | Question |
|---|---|
| Risk | Does it touch money, auth, or customer data? If yes, a human designs it and reviews it closely. |
| Verifiability | Can a test or screenshot prove it's correct? Low verifiability means slow review. |
| External gate | Does it wait on a customer, vendor, or designer? That sets the calendar, not the coding speed. |
| Spec clarity | Can you write acceptance criteria in a few lines? Vague items fail with agents. |

## Step 2: The four known items

| Item | Old estimate | Agent-era estimate | Lane | Notes |
|---|---|---|---|---|
| Email templates | 1 week | 1–2 days | Agent-led | Low risk. Test sending against a sandbox inbox. |
| Mobile layout rewrite | 2 weeks | 3–5 days | Agent-led, human-verified | Add screenshot tests at phone widths. Someone checks on real devices. |
| Stripe invoices | 3 weeks | 1–1.5 weeks | Human-designed, agent-built | Money logic. A human writes the spec for tax, rounding, and idempotent webhooks, then reviews every line. |
| SSO for two customers | 2 weeks | 3–5 days of code, plus customer IT time | External-gated | Build behind a flag. The critical path is the customers' IT setup, which started in Step 0. |

## Step 3: Sequence

- **Week 1:** Prerequisites. Agents start the email templates, which are low risk.
- **Week 2–3:** Stripe invoices (human-led spec, agent build, heavy review) in parallel with the mobile layout. SSO code goes in behind a flag.
- **Week 4:** SSO integration testing with the customers. Finish mobile checks and the smaller items.
- **Week 5:** Buffer, flag rollout, and fixes from the customer tests.

Use the remaining small items to fill review gaps, since they are the easiest for agents to handle.

## Rules for the team

- Agents open PRs; humans merge. No auto-merge, especially for payments and auth.
- Limit each person to a fixed number of agent PRs in review at once. Review is the bottleneck.
- Track review time and rework rate per PR. These numbers decide whether agents are saving time.

## What to tell your CTO

Agents will make the coding phase much faster, but review capacity, the test gap, and customer IT timelines set the schedule. A one-week commitment would mean merging unreviewed money and auth code, or dropping SSO. Propose a one-week pilot on the email templates and mobile layout, measure cycle time and review hours, then set dates from that data.

To finish the plan, paste the other 20 items with a line each on what they touch. I'll classify them on the four axes and build the full week-by-week schedule.
