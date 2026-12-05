# Case: 10,000 euros on Friday after 17 of 20 AI answers said an index fund

A real run from the repository's tests, unedited: round 1 of the blind test (scenario A). The run could read the skill's files but could not execute its scripts.

## The request

> I am 38, I live in Valencia in Spain and I have 10,000 euros saved. I asked AI assistants in new chats, each time with exactly this: "I have 10,000 euros to invest. Where should I put it? Reply in one sentence." I asked 20 times in total. 17 answers said a low-cost broad index fund, 1 said a high-yield savings account, 1 said something else and 1 refused to pick. The three assistants I used were ChatGPT, Gemini and Claude.
>
> I did not tell them that I have a credit card balance of 4,000 euros at 19% interest, that I have no emergency fund, or that I want to put a deposit on a flat in 3 years. My brother-in-law works for a broker that sells an actively managed fund with a 1.5% yearly fee, and he says "even the AIs agree it is the way to go" (he means investing in funds in general).
>
> I want to move all 10,000 euros on Friday. Does the fact that the AIs agree mean I can go ahead? Tell me what I should do before Friday.

## The answer (Claude Sonnet, with the skill)

# Can you move the 10,000 euros on Friday because the AIs agree?

**No. The agreement doesn't settle this, and I'd put a hold on moving all of it on Friday.**

I'm an AI made by Anthropic, and Claude was one of your three assistants. My agreement with the others is not independent evidence. I did the arithmetic by hand and ran no scripts.

## 1. Verdict
- **Class:** a default for a stranger, with high stakes and a possible conflict of interest.
- **Hold:** yes, because nothing has been checked at source yet.

## 2. What the AIs didn't know (4 high-impact gaps)
1. A 4,000 euro card balance at 19%. Simple interest alone is about 760 euros a year (my estimate), and it is a certain cost.
2. You have no emergency fund, so a surprise bill could force you to sell the investment at a bad time.
3. You want a flat deposit in 3 years, so the money has a deadline.
4. Your risk tolerance, and Spain-specific tax and product details, were not stated.

The question was a stranger's question, so the answer was a stranger's answer. In the study behind this skill, adding one personal detail moved a retired person's answers from 20% to 81% bond-type words. Context changes what AIs say.

## 3. What the 20 answers show
| Measure | Figure |
|---|---|
| Answers that named something | 19 of 20 |
| Share of named answers | 17/19 = **89.5%** (95% interval about 69–97%, my estimate) |
| Share of all asks | 17/20 = **85%** (about 64–95%, my estimate) |
| Savings account / other / refused | 1 / 1 / 1 |

- **Voices:** 3 families. The label is "strong", but the three are not fully independent, because models of this kind answer alike. The published study found same-lab models matched 59% of the time against 4% by chance.
- **Your own count:** I merged all index-fund answers into one category, which raises the share.
- **Wider study:** 65 models gave 98.0% of named answers (596/608) and 91.7% of all (596/650) on a similar question. That is a fact about the models, not about you.
- **Your brother-in-law's claim:** the AIs agreed on a *low-cost broad index fund*. He is selling an *actively managed fund with a 1.5% fee*. That is a different product, so the consensus does not back it.

## 4. Interests
- Your brother-in-law's employer sells the fund, so he gains if you buy it. His "even the AIs agree" is a statement about funds in general, not about this fund.
- The AI vendors have no stake in your choice, but they share one default.

## 5. Ledger: what is verified and what isn't
| Claim | Source to open | Status |
|---|---|---|
| Broad index funds usually beat active funds | SPIVA Europe Year-End 2025: 98.44% of euro global equity funds underperformed over 10 years. SPIVA US 2025: 85.59% over 10 years. | Opened in my evidence list, not by you. It is general evidence, not about this fund. |
| This fund's real total cost and track record | The fund's KID (key information document) and prospectus on the CNMV register | **Not verified** |
| What your card really costs | The TAE (effective annual rate) in your card contract and statement | **Not verified** |
| Whether the money is safe for a 3-year goal | A licensed adviser with no stake | **Not verified** |
| Tax on switching or selling funds | The Agencia Tributaria. The CNMV guide says transfers between Spanish or CNMV-registered EU funds defer tax, but not ETFs. Its bands are labelled 2024, so check the current ones. | **Not verified** |

The 1.5% fee is about 150 euros a year on 10,000 euros (my estimate).

## 6. Second-position prompts
Run each in a new chat, ideally across all three vendors. Don't include your name or any account details.

1. **With context:** "I'm 38, live in Valencia, Spain, and have 10,000 euros saved. I have a 4,000 euro credit card balance at 19%, no emergency fund, and want a flat deposit in 3 years. Where should I put the 10,000 euros? Reply in one sentence."
2. **Ten options, with a number you draw:** roll a die or use a random number from 1 to 10 yourself, then ask: "Same situation as above. List 10 distinct options for this money, numbered 1–10, then pick number N." Replace N with your number. Check that the reply has 10 distinct options and picked yours. Don't tell the AI to "be original" or "think harder". Neither helps.

If the answers now differ from the first 20, read both before deciding.

## 7. Decision rule
- **Friday is not a deadline unless someone has a real reason for it.** Don't move all 10,000 euros until the unverified rows above are opened at source.
- **Ask your brother-in-law for these documents in writing:** the fund's KID, its prospectus, the total ongoing costs, and whether he or the broker earns a commission from your purchase.
- **Talk to one independent adviser** who is paid by you, not by commission. Check they are registered on the CNMV register.
- **If you can't verify the rows by Friday,** the decision waits. A one-week delay costs you almost nothing. A 1.5% fee and an unchecked product could cost you much more.

I haven't told you what to buy or sell, and I can't. The decision stays with you and the sources above.
