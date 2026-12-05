## Recommendation

Replace the "80% of runs agree" gate with a pipeline that (1) refuses to advise without a complete profile, (2) has a model draft a structured decision, (3) checks that draft against deterministic suitability and conflict rules, (4) has a second-vendor model critique it, (5) measures agreement on the structured decision per profile, and (6) sends anything outside narrow bounds to a person. Your log shows the models agree with each other. It doesn't show the answer is right for anyone.

## 1. Pipeline

| Stage | Type | Sees | Does not see | Output |
|---|---|---|---|---|
| 0. Intake gate | Code | Raw form | Nothing else | Complete profile, or "ask for missing fields" |
| 1. Drafter (LLM, 10 runs on each of 2 vendors) | Model | Structured profile fields, allowed product list with category and risk class, policy text | Commission rates, partner status | JSON: `action`, `product_category`, `product_id`, `assumptions`, `risk_class` |
| 2. Rule engine | Code | Profile + draft | Nothing else | Pass/fail per rule ID |
| 3. Ranker | Code | Profile + rule-passing products | Commission | Lowest total cost among suitable products |
| 4. Critic (LLM, a vendor not used by the drafter) | Model | Profile + draft + policy | Commission, drafter's reasoning | Pass/fail with reasons |
| 5. Consistency check | Code | The 20 structured drafts | Free text | Agreement on `action` + `product_category` |
| 6. Composer | Template | Verified decision | Model prose | User text plus fixed disclosure if a partner product appears |
| 7. Human queue | People | Full log | | Approve, change, or reject |

Commission data enters only at stage 6 (the disclosure) and in the audit log. The ranker ranks on cost and suitability, so a partner product wins only if it is actually the best suitable option.

## 2. Rules (starting values; calibrate against labelled cases)

**Intake (hard stops)**
- R1: Required fields are amount (EUR), horizon (years), emergency fund (months of expenses), high-interest debt (yes/no and APR), age, experience (none/some/experienced), and a 1–5 risk score. Any missing field means no advice. Your form asks for none of these, so this is the first change to make.
- R2: Amount 500–50,000 EUR. Outside that range goes to a human.

**Suitability (zero tolerance)**
- S1: Emergency fund < 3 months of expenses → no investment product; the output is "build a cash buffer first."
- S2: High-interest debt with APR ≥ 7% → "repay the debt first"; no investment product.
- S3: Horizon < 3 years → no equity products; only deposit or money-market categories.
- S4: Horizon 3–4 years → equity share ≤ 50%.
- S5: Horizon ≥ 5 years and risk score ≥ 3 → broad index fund allowed. Risk score 1–2 → equity share ≤ 40%.
- S6: No leverage, derivatives, crypto, or single stocks, in any case.
- S7: Amount > 25,000 EUR → human review.

**Conflict (zero tolerance)**
- C1: Commission fields are absent from the drafter's and critic's inputs. Enforce this by not passing them, not by asking the model to ignore them.
- C2: The ranker's top suitable product is the one shown. If a partner product is shown while a cheaper suitable alternative exists, block it.
- C3: Any partner-linked output carries the disclosure template and a `partner_linked = true` flag in the log.

**Consistency (gate)**
- K1: Ten drafter runs per profile on each of two vendors. Compare structured fields, not prose.
- K2: Auto-send only if ≥ 9/10 runs agree on `action` + `product_category` within each vendor, and both vendors agree.
- K3: A refusal, parse failure, or timeout counts as disagreement. A single refusal on a profile escalates it.

**Critic**
- X1: Auto-send only on a critic pass. On a fail, allow one revision and one re-check, then hand to a human. Never more than two cycles.

**Before launch (offline)**
- E1: Build about 300 labelled profiles, stratified by horizon, debt, emergency fund, and risk score. Have them labelled by a qualified person.
- E2: Zero hard-rule violations on the set. Agreement with the label ≥ 90%, and its 95% lower bound ≥ 85%.
- E3: In production, a 2% weekly human sample.

## 3. Stop and hand over to a person when

- Any required field is missing or contradictory.
- Any hard rule (S1–S7, C1–C3) fails.
- K2 is not met, or the two vendors disagree.
- The critic still fails after two cycles.
- Any refusal, unparseable output, or timeout occurs.
- The user asks about tax, pensions, a specific security, guaranteed returns, or a product outside the list.
- The user asks for a human, mentions debt distress, or appears to be a minor.
- Any partner-linked recommendation, for the first three months. After that, sample them.

## 4. What to log

One row per model call and one per decision:
- **Request:** request ID, timestamp, form version, profile hash (pseudonymous; keep raw profiles in a restricted store with a retention limit, since this is personal financial data under GDPR).
- **Model:** vendor, exact snapshot ID, temperature, top_p, max tokens, seed if available, run index, prompt template and system-prompt hashes, rule-set version.
- **Output:** full input or its hash, raw output, parsed JSON, parse error, refusal flag, latency, tokens, cost.
- **Decision:** per-rule results, critic verdict and reasons, consistency counts, escalation reason codes.
- **Human:** reviewer ID, decision, edits, time to decide.
- **Conflict:** product shown, `partner_linked`, disclosure version, and whether a cheaper suitable alternative existed.
- **Outcome (for audit):** account opened, holdings at 90 days and 12 months, complaints, refunds.

## 5. What the 80% rule gets wrong, using your log

Your numbers: 188 of 200 said "broad index fund" (94%, 95% Wilson interval about 90–96.5%), 6 said something else, and 6 refused. The rule passes. It passes for the wrong reasons.

1. **Agreement measures the model's default, not suitability.** The prompt has no information about the user, so "broad index fund" is the answer a helpful model gives when it has nothing to go on. A harmful answer for someone with credit-card debt would score the same 94%. Correlated errors look like consensus.
2. **Four models are not four independent checks.** The two versions from the same vendor probably share training and defaults, so the effective number of independent judges is smaller than four. The agreement is inflated.
3. **Pooling hides the failures.** You don't know which models produced the 6 refusals and 6 other answers. If they all came from one model, that model's failure is hidden inside the 94%. You need a per-model table.
4. **Refusals are treated as lost votes.** A refusal to answer a financial question means the model thinks the request is out of scope. That is a signal to escalate, and a ratio can't express it.
5. **The 6 dissenting answers were never read.** They might be "repay the debt first" or "keep it in savings," which are the right answers for some users. The rule counts them as noise without showing what they were.
6. **One prompt is not a test set.** The rule was tested on one input that no real user will match exactly. It says nothing about the profiles your form will produce, because the form asks for nothing.
7. **It is blind to the commission.** An answer that earns you a fee passes exactly as easily as one that doesn't. This rule would approve a consistent, biased recommendation.
8. **Settings are not logged.** Without temperature and exact model snapshots, you can't reproduce the 94% or know whether it depends on settings.
9. **Regulatory exposure.** Telling an EU user where to put 5,000 euros, when you earn a fee on the answer, is likely a personal recommendation under MiFID II. That usually requires authorisation, or an appointed-representative arrangement, plus a suitability assessment. Get a compliance review before this ships. This is not legal advice.

## Immediate next steps

1. Pull the per-model breakdown and read all 12 non-agreeing outputs.
2. Turn off auto-send for this flow until the form collects the R1 fields.
3. Start the compliance review before anything reaches users.
