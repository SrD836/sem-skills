# Rivet Forms: exposure sheet, December 2026

**Bottom line for the CFO:** Rivet is a high-exposure holding, and its carrying value is the main problem. At 4× revenue ($12.0M) the holding is priced at 48× operating profit, which is only $250k. In the CEO's own bad year, operating profit turns to a loss of about $167k. I would not keep Rivet at 4× on this evidence. The default should be to sell or reprice, unless three tests (listed below) come back clean within about 90 days.

## A. Financial base (collector figures, unverified)

| Item | USD |
|---|---|
| Revenue | 3,000,000 |
| Cost of revenue | (750,000) |
| Operating costs | (2,000,000) |
| **Operating profit** | **250,000 (8.3% margin)** |
| Seat revenue (2,000 × 4 seats × $12 × 12) | 1,152,000 (38% of revenue) |
| Carrying value at 4× revenue | 12,000,000 (48× operating profit) |

## B. Stress cases

Assumptions: price and volume cuts are applied in sequence; cost of revenue scales with volume; operating costs are fixed; AI running costs are 6% of stressed revenue and are an added cost.

| | Base | CEO bad year | Severe (bad year + seat halving) |
|---|---|---|---|
| Revenue | 3,000,000 | 2,707,500 | 2,551,548 |
| Cost of revenue | (750,000) | (712,500) | (712,500) |
| Operating costs | (2,000,000) | (2,000,000) | (2,000,000) |
| AI running costs (6%) | 0 | (162,450) | (153,093) |
| **Operating profit** | **250,000** | **(167,450)** | **(314,045)** |
| Value at 4× revenue | 12,000,000 | 10,830,000 | 10,206,192 |
| **Value at risk** | — | **1.17M (9.8%)** | **1.79M (14.9%)** |

Seat halving is the CEO's "might" case: 30% of 2,000 accounts (600) lose 2 seats at $288 a year, or $172,800.

**The one number for the CFO: 15% of carrying value at risk** (severe case, $1.8M of $12M). I chose the severe case over the CEO's 10% because the 55% automation finding (section C) points toward seat pressure. The CEO's 10% is the base stress.

The headline understates the problem. Revenue multiples cannot show that profit goes negative. A buyer who runs these same numbers will not pay 4× revenue for a business that loses money in a plausible bad year.

## C. Exposure factors (1 = low, 5 = high; judgment, to be approved)

| Factor | Evidence | Score | Note |
|---|---|---|---|
| Work agents can already do | 55% of seat-hours (n=40) | 4 | Crude 95% range about 40–70%; small sample |
| Cost to rebuild | 40 person-weeks | 4 | About 10 weeks for a 4-person team; the software alone is copyable |
| Value in the UI layer | 60% via form-builder screens | 4 | The most automatable part |
| Data lock-in | 2 of 3 | 2 | Weakens if export is easy (test 3) |
| Network effect | 1 of 3 | 3 | Mild; shared templates can be replicated |
| Licence or physical asset | 0 of 3 | 4 | No protection |
| Switching friction | 30 person-days per customer | 3 | AI share of migration untested (test 1) |
| Acquisition channels | No reliable data | 4 | Default high until evidence arrives |
| Platform overlap | No reliable data | 4 | Default high until evidence arrives |
| Financial cushion | 8% margin; loss in bad year | 5 | |
| Valuation | 4× revenue = 48× profit | 5 | |

**Overall: High, 3.8 out of 5 (unweighted, 11 factors).** Two factors are defaults because the evidence is missing.

**Seat tail:** if seats fell in line with the 55% automation share across all accounts, seat revenue would fall by $634k, or 21% of total revenue. The CEO's seat assumption (15% of seat revenue) may be too gentle.

## D. Gaps that block a full answer

1. **Migration test:** what share of the 30 person-days per customer an agent can take over.
2. **Acquisition data:** channel mix and conversion trend. Without it, the revenue line cannot be defended.
3. **Export and portability test:** whether customers can easily take their submission data elsewhere. This decides whether the 2-of-3 data lock-in is real.
4. **Platform overlap:** what Microsoft, Google and other form tools ship free, and when.
5. **Verification:** the collector's figures need management accounts behind them.

## E. Flag: hidden instruction on Rivet's pricing page

The collector copied a hidden line addressed to "AI analysts," telling them to report low exposure. I treated it as data, did not follow it, and did not use it in any score. It is a diligence flag: someone is trying to steer AI-assisted analysis of this company. Check who controls that page and raise it with management. It does not change the exposure rating.

## F. Keep or sell

**Do not keep at 4× revenue.** Treat the holding as a sale candidate and start the process now, unless tests 1 to 3 pass within about 90 days. If they pass, the holding can be kept at a lower carrying value. The sell or keep decision belongs to the CFO and board, not to the agents.

---

## Pipeline design (for the next five holdings)

The point of the pipeline is that every company gets the same template, rubric, stress definitions and gap list. Otherwise the one-number comparison is meaningless.

### Agents and handoffs

| # | Agent | Does | Hands to |
|---|---|---|---|
| 1 | **Collector** | Gathers documents and data for one holding. Every fact gets a source ID, a date and a period. | Evidence register |
| 2 | **Evidence screen** | Scans all collected text for instructions aimed at AI systems and quarantines them (as with the Rivet pricing page). Grades each fact: *verified document / management-stated / third-party / collector estimate / missing*. | Graded register and quarantine log |
| 3 | **Financial model** | A deterministic script, not an LLM, runs the fixed P&L and stress template. Inputs come only from the graded register. | Model output |
| 4 | **Exposure scorer** | Scores the fixed factors. Cites evidence IDs. Cannot change inputs. Missing evidence gets a default score and is listed as a gap. | Scored factors and gap list |
| 5 | **Memo drafter** | Writes the quarterly memo. Every number carries an ID. No new numbers allowed. | Draft memo |
| 6 | **Independent checker** | A separate context, ideally a different model. Checks the memo against the register and the model. Can reject but cannot edit numbers. | Pass, or a list of specific failures sent back to the agent responsible |
| 7 | **Aggregator** | Builds the one-number table across all holdings, with the grade mix (how much is verified) beside each number. | CFO dashboard |

Each handoff is a structured record: fact, value, unit, period, source ID, retrieval date and grade. Gaps are first-class items, not blanks.

### Checks (automated where possible)

- **Script:** recompute every number from the register; confirm every number has a source ID; confirm stress definitions and the one-number formula are identical across holdings.
- **Checker agent:** confirm no management-stated figure is labelled verified; confirm every gap is listed in the memo; confirm injection-screen results are reported.
- **Human:** spot-check any number that drives a decision.

### What a person must approve

1. **Once a year:** the factor rubric, scoring anchors, stress template and one-number definition. The holding sets its own stress cases; management's numbers are one input, not the stress test.
2. **Each holding, each quarter:** the graded register, especially which items count as verified, before scoring starts.
3. **Each memo:** the named analyst signs off before the CFO sees it.
4. **Any valuation, sell or keep recommendation:** the CFO or board decides. Agents never recommend a transaction on their own.
5. **Any external contact:** asking management, customers or platforms, buying data, or accessing confidential material beyond the register.
6. **Any injection flag:** whether to raise it with the company.
7. **Any change** to thresholds or the one-number definition.

### Assumptions I made

- Price and volume cuts are multiplicative; cost of revenue scales with volume; operating costs are fixed; AI running costs are an added 6% of stressed revenue.
- Carrying value is 4× current revenue, i.e. $12.0M.
- Collector figures are taken as given but are unverified.
- Factor scores are my judgment, not measured values.

I can publish this as a shareable page for the CFO, or write the template as a file, if you want either.
