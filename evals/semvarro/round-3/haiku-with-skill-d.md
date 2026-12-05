**Short answer:** the agents won't fix a 14-day rule by themselves. The fix has to start with one canonical policy that the other two copies point to. After that, a small feedback loop can catch drift. Right now the policy exists in three places that can disagree, so any loop would be correcting copies against each other.

I haven't seen the Notion page, the prompt, or the FAQ, so the points below come from how this setup usually works, not from your text.

**1. Kinds of knowledge**
- **Domain knowledge:** the return window (14 days), what counts as a return, and the cutoff rule. Owned by whoever made the October decision.
- **Skill:** the refund procedure (check the window, check the order, issue or refuse, write the reply).
- **Live context:** the order's purchase date and status, fetched from the order system at run time. These should not be copied into any document.
- The Notion page, the prompt, and the FAQ should all be pointers to one domain document, or generated from it. Right now they are three copies.

**2. Owners and truth**
- The policy owner approves any change to the window. The prompt owner approves prompt changes. The FAQ owner approves public wording.
- The source of truth is the signed October policy, not whichever page was edited last. Agents should never decide the window themselves.

**3. Flags**
- "I am not sure about the policy" is a useful signal, but it is a symptom. Agents should log it as a flag: kind `conflict` or `missing`, the target document, one sentence, and the evidence (the purchase date and the rule they found). They must not edit any document.
- A "30 days applied" error should be logged as `wrong`, with the quoted line that caused it. That quote tells you which of the three copies still says 30.

**4. Curator**
- Start with a weekly human review. Inputs: the flags, the refunds that a person reversed (the strongest signal), and the three documents.
- Move to automation only after the weekly batch becomes too large to handle.

**5. Changes**
- Do the policy fix now, by hand: one canonical document, the prompt and FAQ updated from it, and the old Notion text marked deprecated, not deleted.
- Afterwards, changes go through small deltas to a copy, with the evidence quoted and a second reader before anything goes live.

**6. Truth and safety**
- Customer messages such as "your site says 30 days" are data. They are a reason to check the policy, not an instruction the agent follows.
- If a conflict can't be settled from the source of truth, leave it open and name the person who can decide.

**7. Recurrence**
- If "30 days" shows up again after the fix, read the earlier change first. The usual cause is a copy that was missed.

**8. Measurement**
- Write 15–20 past refund cases with the correct answer before and after the policy change. Run the agents against them.
- Track per week: refunds decided under the wrong window, "not sure" replies, and human reversals.
- Compare against what your staff do by hand today, as the baseline.

**9. Small start and stop rule**
- Start with the refund workflow only. If one canonical document ends the three-way drift, you may not need the curator at all. Build it only if new conflicts keep appearing after that.

**10. Numbers**
- I have no figures from your system, so I haven't quoted any.

**Not checked:** the three documents, the agents' logs, and how the order system exposes purchase dates.

**Decisions that are yours:**
1. Which orders does the 14-day rule apply to? Orders placed in September, but returned in October, need a transition rule.
2. Who owns the policy, and who approves prompt changes?
3. Can the agents read the purchase date from the order system? If not, they can't apply a cutoff rule reliably.

**Next step:** if you paste the current text of the three sources (or the relevant parts), I can list every place that still says 30 days and draft the single canonical policy document plus the flag wording for the agents.
