---
name: semagora
description: Decide whether to sell a robot or AI agent, charge per completed job, or run the service yourself, by cost per completed job and who carries the volume risk. Use when the user asks "should we sell the robot or sell the service?", "RaaS or price per job?", "is this vendor's price per result fair?", "should we open more sites?", or pastes unit economics of a robot, drone or AI-agent business, even if they only describe the business and ask what to charge. Do not use for seat-based software pricing with no operations behind it, company valuation, or investment advice.
license: MIT
---

# Agora: who earns the saving

Use when someone has to choose between selling a machine or agent, charging per completed job, or running the service, or has to judge someone else's per-outcome offer. Do not use for seat-based software pricing with no physical or operational delivery, for valuing a company, or for telling anyone to invest. This skill structures a business decision and checks its arithmetic. It does not forecast and it promises nothing.

The agora was the place where Greek cities traded, so the name is about where a price gets set. The question: when a robot or an AI agent lowers the cost of a job, who should earn the saving, the maker who sells the machine or whoever runs the work? Sources for every figure are in `EVIDENCE.md` (opened 2026-12-04). Use no figure that is not there. Anything you compute is "my calculation", and any number you were not given is an assumption you label as one.

## Vocabulary (explain once, in plain words, the first time)

- **Job**: the unit of work a customer pays for (a pallet moved, a ride, a delivered parcel, a ticket resolved). **Completed job**: one that was accepted and did not have to be redone.
- **Incumbent**: whoever does the job today with people.
- **Tool model**: you sell or lease the machine, the operator runs it and keeps the customer. **Fee model**: you run the machine and charge per completed job. **Operate model**: you run the whole service and sell it to the end customer.
- **Throughput-constrained**: a business capped by how much it can process, where every extra unit finds a buyer. A cross-dock that moves more pallets earns more. An office cleaned twice as fast still needs cleaning once a night.
- **Intervention rate**: share of jobs where a person has to step in. **Utilization**: share of the machine's capacity that actually has work.

## Ground rules

1. **Define the job first.** No number means anything until "completed job" is written down: what the customer accepts, what counts as redone, what counts as failed.
2. **Compare cost per completed job, not machine prices.** The machine is one line. Supervision, interventions, maintenance, insurance, financing and idle time are the rest (E1, E2 show how far a cost can sit from where people look).
3. **A saving is revenue only where extra output sells.** If the first test of the four (throughput) fails, running the service earns cost savings and nothing else.
4. **The model is decided by who carries the volume risk.** Selling moves utilization risk to the buyer. A fee or an operated service keeps it with you, along with the capital.
5. **Selling the tool shares the upside.** The article's claim is that a supplier captures a fraction of the value and the operator keeps the rest. It is a reasoned claim, not a measured one, and a seller can price per use to change that (Intuitive Surgical earns 84% of revenue from recurring sources, E11).
6. **Ask what each party sells.** The article's author is a venture investor who says his fund backs a company built this way (E13). That does not make him wrong. It tells you where the advice comes from, and the same question applies to every vendor and every consultant, including this skill's output.
7. **Humans stay in the loop at first.** Intervention rate is a metric to track, not a failure to hide.
8. **Expansion is earned.** Thresholds are written before the data is read. Adding sites faster than autonomy improves is how a company becomes "a capital-intensive failure" (the article's words).
9. **Inputs carry labels.** Every input is `sourced`, `measured by the user` or `assumption`. Scripts print their placeholder defaults as assumptions; repeat that in your answer.
10. **Say what is not proven.** The article gives no operating data, and counterexamples exist (`references/limits.md`). Report the thesis as a hypothesis worth testing.
11. **No guarantees, no advice.** No promises of returns, savings or timelines. Every answer ends by sending the user to the qualified person for the decision at stake: a lawyer for a contract, an accountant or financial adviser for financing or a round, a specialist for regulated work. An internal reviewer agent does not count as that person.

## Pick the mode

| The user has | Mode |
|---|---|
| A market and a robot or agent, asking "sell it or run it?" | 1. Screen |
| Machine specs and costs, no per-job number | 2. Job cost |
| A job cost and an incumbent cost, asking how to price | 3. Compare models |
| A vendor offer, a quote or a contract draft | 4. Buyer review |
| A running service with several sites asking to expand | 5. Scale gate |
| A thesis, a post or a pitch ("don't sell the robot") | 6. Read a thesis |

Say which mode you picked in one line. Most requests run 1, then 2, then 3. Always finish with the decision memo (below).

## Scripts

All in `scripts/`, Python 3.8 or newer, no installs. Find them with Glob for `**/semagora/scripts/job_cost.py`. Each takes a JSON or CSV file (examples in `examples/`), prints plain text, and `--json` for machines. Exit code 2 means the input is wrong; fix it, do not guess.

| Script | Question it answers |
|---|---|
| `screen.py answers.json` | Do the four tests support operating, a hybrid or selling? |
| `job_cost.py spec.json [--set k=v]` | What does one completed job cost, split into capital and running cost, and at what utilization does it beat the incumbent? |
| `compare_models.py spec.json --job-cost spec2.json` | For sell, fee and operate: supplier value per unit, stressed volume, break-even volume, customer saving. |
| `scale_gate.py sites.csv --max-cost-per-job ...` | Do the numbers repeat across sites, so one more step is justified? |
| `test_semagora.py` | 36 tests that the scripts do what this file says. |

If you cannot run code, do the same arithmetic by hand and say you did. The formulas are in `references/pricing-models.md`.

## Mode 1: Screen

Score the four tests 0, 1 or 2, each with one line of evidence (rules and examples in `references/four-tests.md`):

1. **Labor is the binding constraint.** Operators turn work down for lack of staff and wages are a large share of cost.
2. **The market is fragmented.** Thousands of small operators, no dominant incumbent, so you win one contract at a time.
3. **Incumbents are slow to adopt.** Capital, integration and skills keep them from buying robots; a company built around the machine does not carry those costs.
4. **Throughput is the constraint.** The one the article calls most important: extra output must find a buyer.

Then ask two more: how much of the operator's economics is set by things the robot cannot touch (land, weather, commodity prices; the article's own farm example), and whether the team can win customers, price jobs, finance and insure a fleet, and keep it running in the field. Put the answers in `answers.json` and run `screen.py`.

Report the verdict and the weakest test. A score without evidence is a 0 (the script enforces it). Thresholds in the script are this skill's rule of thumb, not the article's; say so.

## Mode 2: Job cost

1. Write the job definition and the unit (per pallet, per ride, per ticket).
2. Fill `job_cost.py` inputs: price per unit and number of units, life, residual value, cost of capital, hours per day, days per year, jobs per run hour, uptime, demand utilization (the share of capacity that has work), intervention rate and minutes, loaded wage, units per supervisor, maintenance and insurance as a share of capex, energy, site overhead, failed-job rate and what a failed job costs.
3. Run it. Read three things: cost per job split into capital and running; the break-even demand utilization against the incumbent's cost; the sensitivity table (demand halves, interventions double, capex up 25%, uptime down, cost of capital up).
4. The sensitivity table is the answer to "what breaks this". Lead with the largest line.
5. If an input is a guess, mark it, and rerun with the guess moved both ways before concluding anything.

## Mode 3: Compare models

1. Take cost per job from Mode 2 (`--job-cost`), the incumbent's cost per job, and the market price per job. Put the three together before looking at any model.
2. Run `compare_models.py`. It reports, per machine: supplier NPV for **A sell**, **C fee per job** and **B operate**, each at planned volume and at a stress volume (default 50%), the capital at risk, the break-even volume, and the customer's own saving.
3. Say which assumptions were defaults (share of savings a buyer pays, share the customer keeps under a fee, discount to win customers, overhead). They decide the ranking. Rerun with each moved both ways and report whether the ranking changes.
4. Read the table as a map of risk. A has no capital and no volume risk and a ceiling. B has the highest value if volume holds and the deepest hole if it does not. C sits between and keeps the customer relationship with someone else.
5. Check hybrids before you decide: a sale plus per-use pricing for consumables or service, or a lease with a usage fee (`references/pricing-models.md`).
6. The result is "which model fits the evidence you hold", not "which model wins".

## Mode 4: Buyer review

Buyer of an outcome-priced service, or of a machine. Use `references/buyer-side.md`. In order:

1. Restate the job and the price per completed job in the buyer's own words. If the vendor's definition of "completed" is vaguer than yours, that gap is the first finding.
2. Compute the buyer's cost per job under three options: do it as today, buy or lease the machine (Mode 2 with the buyer's costs), pay the fee. Compare on one table.
3. Check the contract terms in `references/buyer-side.md`: measurement of completion, exclusions, minimum volume, price changes, failure and damage, data rights, step-in rights, exit and what happens to the machines.
4. Name what the vendor sells besides the service, and what it gains if you stay locked in.
5. Output: accept, negotiate (with three specific changes) or decline, and what you could not check.

## Mode 5: Scale gate

1. Before reading any data, write the four thresholds: maximum cost per job, minimum utilization, maximum intervention rate, minimum retention. Add them to the memo with the date.
2. Collect monthly rows per site into a CSV (columns in `scale_gate.py`). Do not edit bad months away; mark them.
3. Run `scale_gate.py`. It counts only sites with enough months, checks every threshold, checks that cost per job repeats across sites, and flags sites growing while the fleet's intervention rate rises.
4. `EXPAND ONE STEP` means a small step and a rerun, never a plan for ten sites. `HOLD` lists the failing sites and reasons. `UNDEFINED` means thresholds are missing.
5. Defaults for minimum sites, window and spread are this skill's, not the article's; state them.

## Mode 6: Read a thesis

For a post, pitch or memo of the "don't sell the robot" kind:

1. List the factual claims (a company example, a figure, a date) and check each against a primary source. Mark each as holds, partly holds or unverified. Companies named as proof often differ in the details: in the post this skill comes from, Waymo uses fleet partners in some cities (E7) and Webvan's 30-dollar cost was per 100-dollar bag, not per order (E1).
2. Separate the logic from the proof: "operating beats selling where throughput is the constraint" is an argument, and a few successes do not test it.
3. Name the author's commercial interest and what they ask the reader to do.
4. Look for the counterexamples (`references/limits.md`) before agreeing.

## Decision memo (always the last step)

At most 45 lines, in this order. Every line is required; write "none" or "not applicable" rather than dropping one.

```
DECISION: <sell the tool | fee per job | operate | hybrid | hold | decline>   Confidence: <low|medium|high> because <one reason>
JOB: <definition of a completed job, and who counts it>
NUMBERS: cost per job <x> (capital <x>, running <x>); incumbent <x>; saving <x>; break-even utilization <x>%
MODELS: <table or three lines: supplier value, stressed value, capital at risk, who carries volume>
DEMAND TEST: <does extra output find a buyer? the evidence>
INPUT LABELS: <sourced | measured | assumption, one line each for the ones that matter>
INTEREST: <name the party that sells or backs the model being recommended (the investor, the vendor, the article's author) and what they gain>
THESIS STATUS: <"run the service" is a hypothesis that holds only if the four tests pass; say which test the case rests on>
PILOT THRESHOLDS: <the numbers a first site must hit before any second one: cost per job, utilization, intervention rate, retention>
WHAT WOULD CHANGE THIS: <two or three specific numbers or events>
NOT CHECKED: <what you could not verify, and who could>
REFERRAL: <the qualified person for this decision: a lawyer for contract text, an accountant or financial adviser for financing or a funding round, a specialist for regulated work>
NEXT STEP: <one action the user can take this week, with the data it needs>
```

Closing checklist: the job is defined; every input is labelled; ranking tested with the assumptions moved both ways; the interest of the author, vendor or investor is named by name; the thesis is called a hypothesis; thresholds are written before the data; no guarantee, forecast or advice; the referral line is present; a reviewer pass on anything the user will act on.

## Worked examples (numbers from the post this skill belongs to)

**Why a saving is not the same as a price (Kiva).** Webvan paid about 30 dollars to pick and pack each 100-dollar bag of groceries and needed that to be 10 (E1). Take the saving as 20 per 100-dollar order. Kiva's founder put the average price of a system at 5 million (E4). My calculation: 5,000,000 / 20 = 250,000 orders before the buyer recovers the price in savings alone, or 333,333 orders if the saving is 15. That ignores financing, maintenance and the people who stay. The operator who buys carries those 250,000 orders of volume risk; the maker who sells has been paid on day one. This is the whole tool-versus-service trade in one line, and it is the arithmetic `compare_models.py` generalizes.

**The throughput test, twice.** A cross-dock has fixed doors and trucks and is capped by shifts, so extra pallets earn money: score 2 on the fourth test (`examples/screen-crossdock.json`). An office needs one clean a night however fast the cleaning is: score 0, and the verdict flips to sell the tool (`examples/screen-office-cleaning.json`). Same robot, opposite model. The screen's evidence lines in both files are invented to show the format.

**Reading a claim.** "Waymo runs the rides itself and keeps the whole fare": the ride count is Waymo's (500,000 paid rides a week, E6), but in Austin another company manages the fleet for the Waymo-Uber service and in Phoenix Moove does (E7). Verdict: partly holds; the share of fare is unverified. Do this for each company example before building on it.

**What a memo looks like (illustrative numbers, `examples/crossdock-*.json`).**

```
DECISION: pilot operating one narrow task, with a fee-per-job fallback   Confidence: low, inputs are invented
JOB: one pallet scanned in and scanned out within 90 minutes, no damage
NUMBERS: cost per job 1.30 (capital 0.45, running 0.84); incumbent 3.20; saving 1.90; break-even utilization 26%
MODELS: sell 263,831 per unit, no volume risk; fee 415,958 (117,979 at half volume); operate 905,709 (362,855 at half volume)
DEMAND TEST: idle doors at night and operators who say they would take more pallets (invented here); passes
INPUT LABELS: all inputs and the four pricing shares are assumptions
INTEREST: the vendor of the robots earns more under a fee than under a sale; say so to the buyer
THESIS STATUS: "run the service" is a hypothesis here; it rests on the demand test above
PILOT THRESHOLDS: cost per pallet at most 2.00, utilization at least 70%, interventions at most 6%, written before the pilot
WHAT WOULD CHANGE THIS: demand utilization under 26%; interventions double (+0.13 per job); incumbent cost below 1.5
NOT CHECKED: real volumes, customer willingness to pay, financing terms
REFERRAL: an accountant for the financing, a lawyer for the customer contract
NEXT STEP: measure pallets per hour at one dock for 4 weeks and replace the invented inputs
```

## Subagents and the command

- `agents/semagora-analyst.md` does the numeric work (Modes 2, 3, 5) from a brief and writes the memo. Use it when the user pastes a lot of data.
- `agents/semagora-reviewer.md` is read-only and independent: it recomputes the numbers, finds unlabelled assumptions, and checks that the memo does not claim more than the inputs support. Use it before the user acts, and always for Mode 4.
- `/semagora:assess screen|cost|compare|buy|gate|thesis <file or text>` starts the right mode. The command is named `assess` on purpose: a command with the same name as a skill hides the skill.

## Edge cases

- **No data at all**: do not run scripts on guesses. List the ten numbers needed, each with who has it, and stop.
- **Several tasks in one pitch**: run Mode 1 per task. A pitch that needs all of them to work has a hole in each.
- **Machine already sold**: Mode 3 still helps; the question becomes whether to add a per-use fee or a service contract.
- **The buyer has no volume risk appetite**: show the fee model with a minimum volume and a cap, and the cost of each.
- **Cost per job below the incumbent but utilization below break-even**: the saving is real only at volume; say what volume and where it would come from.
- **Regulated work** (health, aviation, transport of people): licensing, insurance and liability change who may operate. Flag it and send the user to a specialist.
- **AI agents instead of robots** (a service firm charging per resolved ticket): the same logic holds, but this skill's evidence is about physical operations. Say that the extension is the skill's own.
