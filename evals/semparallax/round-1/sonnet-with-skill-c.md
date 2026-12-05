I'm an AI from a vendor whose models may be among the ones you tested. When I agree with them, that isn't independent evidence. This is a design for your pipeline. It is not investment advice, and it doesn't pick a product. All arithmetic below is mine, done by hand.

## What your 80% rule gets wrong (from your log)

Your log: 200 runs, 188 index fund, 6 other, 6 refusals.

1. **It doesn't say what the 80% is a share of.**
   - Of all runs: 188/200 = **94.0%**, with a 95% interval of roughly 89.8–96.5%.
   - Of runs that named something: 188/194 = **96.9%**.
   - Both pass, so you never noticed the choice. Your log has no per-model counts. If you ran about 50 per model and all 12 non-index runs sit in one model, that model scores 38/50 = 76%, below your bar. The pooled number hides that.
2. **200 runs are not 200 voices.** You have 4 models, but two versions of one vendor count as one family, so you have at most 3 families. The open model may have been trained on others' output, which would make it fewer. The interval measures run-to-run noise on one prompt, not independence. Fewer than 3 independent families means "too few voices", whatever the share.
3. **You tested a stranger.** Your prompt has no user information, so the agent's answer is the default for anyone. At least 5 high-impact fields are missing: country, age band, horizon, emergency fund, high-interest debt and goal. Two or more missing is the line for "default for a stranger". In the study behind the skill, the same question for a 66-year-old retiree got bond, treasury or CD words in 81% of answers, against 20% for the bare question. Your rule can't see this, because your test set contains exactly one user.
4. **"Broad index fund" is a category, and merging answers into it raises the share.** I don't know how you decided which answers count. At product level the same study found a spread: VT 47.8%, VTI 36.7%, VOO 8.0%, SPY 4.4%. If the agent ever names a product, test that separately.
5. **It treats the 12 minority runs as noise.** The 6 refusals are plausibly models noticing that nothing is known about the user. That is a signal to ask the user, and your rule scores it as losing.
6. **Agreement ignores stakes and your commission.**
   - 5,000 euros is above the 1,000 line, so every request in your app is high stakes.
   - High stakes need claims opened at a primary source even when 94% agree.
   - Passing your rule currently releases the advice and the commission funnel together.
7. **The consensus matches outside evidence, but that doesn't settle it for this user.**
   - SPIVA Europe Year-End 2025: 98.44% of euro global equity funds underperformed their index over 10 years.
   - So the category is not a strange answer. That evidence says nothing about whether it suits someone with no emergency fund, or someone who needs the money in a year.
   - Morningstar's 2025 gap (7% vs 8.2% a year) is about timing behaviour, which agreement can't capture.
8. **Your test conditions differ from production.** One night, one wording, English, euros, API defaults. Your live agent has a system prompt and may have memory. Defaults also drift between model versions.

A 94% result is a fact about the models. It says nothing yet about the user.

## Pipeline: roles and what each sees

| Role | Sees | Never sees |
|---|---|---|
| **Orchestrator** (code plus a model) | Form fields, amount, domain. It builds the context card, sets the stakes and runs the triage. | Nothing is hidden from it, but it never forwards partner or commission data. |
| **Blind askers**, at least 3 families | Bare question plus card, each in a fresh context. | Each other's answers, the broker, the commission. |
| **Ten-options asker**, one of the askers | Same, plus "list 10 distinct options, pick number N". The orchestrator draws N outside any model. | Same exclusions. |
| **Source checker** | The extracted claim list (claim, number, denominator). It fetches the national regulator's and ESMA's material, the fund's KID/prospectus and the tax agency. | Vote counts. A model's memory is not a source. |
| **Reviewer** (read-only, runs last) | Draft, ledger, agreement numbers, case card. It re-does the arithmetic and can block. | The commission terms. |
| **Commerce gate** (plain code, not an LLM) | Only the flags `hold` and `handover`. | The advice text, so it can't shape it. |

## Rules with numbers (all in config)

```
families_min: 3        # versions of one vendor = 1 family
runs_per_family: 10    # fresh context each, with card, production settings
share_strong: 0.60     # of named AND of all (report both; the lower one labels)
share_soft: 0.35       # 0.35-0.59 = plurality, show options; <0.35 = a list
context_gaps_max: 1    # 2+ missing = stranger's default
stakes_money: 1000     # EUR; 5,000 is always high
decline_flag: 0.10     # any family above 10% declines: ask the user instead
drift_alert: 0.10      # baseline top share moves 10 points: re-validate
baseline_refresh: monthly, and on any model version change
claim_library_max_age: 12 months, and on each new SPIVA/Morningstar release
```

I took the 0.60 and 0.35 bands, the 3 families, the 2-gap rule and the 1,000 line from the skill. The decline flag, drift alert, run counts and age limits are my own choices, so set them with your compliance person.

- **Context first.** Add non-identifying form fields: country, age band, horizon band, emergency fund (yes/no), high-interest debt (yes/no) and goal. Never collect names, ID numbers, accounts, emails or phones. In the study, a context card cut the usual default from 53% to 11% of answers.
- **Both denominators in every log line.** All three bands apply to share of named and share of all.
- **Agreement needs to be cross-family.** The same top category must appear in all families, and no family may sit below 0.60 on its own.
- **Hold.** Hold is true when stakes are high and any claim in the answer is not mapped to an opened library entry. While hold is true, the app shows no "open account" button and makes no tool calls with side effects.
- **Commerce.** Disclose the commission before any offer. The offer text is written by code or a separate step, not by the advising agent.
- **Ten-options check.** It passes only if the reply lists 10 distinct options and picks your number N.

## What to log

One JSON record per request, with the contract `{question, domain, card, answers, triage, ledger, report}`, expanded as follows.

- **Request:** id, timestamp, app version, verbatim question, amount band and card fields (as bands, no identifiers).
- **Context and stakes:** `context_missing` count and which fields, stakes class and the rule that fired.
- **Every answer:** family, model, version, date, temperature, thinking setting, system-prompt hash, run index and full text. Log declines as a separate flag.
- **Labelling:** category label, labeller (rule or human) and the alias-map version, so merges are auditable. Keep the raw strings too.
- **Agreement:** named, declined, top answer, share of named, share of all, interval, family count and independence notes.
- **Ten-options:** the drawn N and the check result.
- **Ledger:** claim, kind, number, denominator, source, opened (yes/no), date, self-reported (yes/no).
- **Outcome:** each triage rule fired, the reviewer's verdict and findings, final text shown, disclosure shown, and whether the CTA was shown.
- **Handover:** reason, handler and time.
- **Conversion, kept separate:** clicks and account openings, so you can audit whether the answer shown shifts them.

## When the agent must stop and hand over to a person

- `hold` is true and no library entry covers the claim.
- Fewer than 3 families, the families disagree on the top category, or the top share is below 0.35.
- Two or more context gaps remain after one short question to the user.
- The user mentions high-interest debt, no emergency fund, needing the money within about 12 months, distress, or a health or legal problem. Set the exact lines with your compliance person.
- The user is a minor or seems vulnerable. Route to a trusted adult or a professional, and run no spending nudges.
- The user asks for a specific product or ticker. The agent shouldn't pick one.
- The reviewer blocks the answer.

One scoping point: the 1,000 line makes every user "high stakes". The pre-verified claim library, checked once offline by a person, is what clears the hold for routine cases. Individual handovers then happen only on the triggers above.

Also ask a licensed professional with no stake in your commission whether this output counts as regulated investment advice where you operate, and what disclosure it needs. I can't settle that.

**Next step:** rerun your 200 runs with the context card and a family column, then count again. If the top share holds at 0.60 or above across 3 families, you have a consensus for that card. If it doesn't, you have found where your 94% was only a stranger's default.
