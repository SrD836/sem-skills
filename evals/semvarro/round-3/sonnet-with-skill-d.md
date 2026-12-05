This is a design question: how to build a loop that finds and fixes wrong agent knowledge. I haven't looked at your Notion page, prompt or FAQ, so everything below is a design to apply, not an audit.

## Why it keeps happening

The refund window is one fact stored in three places, so any edit can leave the other two stale. In October someone updated some of them and not the rest. The agents have no way to tell you which copy they trusted. The "I am not sure about the policy" message is the first useful signal you have, but it's free text that nobody collects.

## Do this today, before any new machinery

1. Settle the 14 days with the policy owner, not by guessing which copy is newest.
2. Fix all three places.
3. Ask what happens to orders placed before October. That is a business decision for the owner, not for the agents.
4. Check the refunds the agents granted since October under the 30-day rule. That is your real cost so far.

## The loop

**Kinds of knowledge**
- **Domain knowledge**: the refund window and the rules for exceptions. These change rarely and need an owner.
- **Skill**: how an agent handles a refund request, including the steps and the reply template.
- **Data-access pointer**: where to find the order date and the return status. Agents should query the order system for these. Don't copy them into a document.
- **Live context**: this customer's order date and today's date. Fetch at run time.

**Owners**
- The refund policy gets one owner, probably whoever runs support or finance. Only they approve a change to the window.
- Each skill gets a reviewer.
- A pointer is approved when its check passes.
- Every document carries three fields: owner, source, and last-verified date.

**One home for the fact**
- The Notion page becomes the single source of truth.
- The agents' prompt should not contain the number. It should say "refund rules are in the policy document" and load that document.
- The public FAQ is the one copy you can't load automatically. Give it a "check against policy" step each time the policy owner changes the policy. That step is part of the change, not a separate task.

**Flags**
- Agents report gaps and never edit shared knowledge.
- Replace "I am not sure" with a short structured report containing:
  - Kind: missing, wrong, outdated, conflict or unclear.
  - The document it concerns.
  - One sentence.
  - Evidence, such as a quote or the two conflicting lines. This is required for wrong, outdated and conflict.
  - What the agent did instead.
- Cap flags at about 5 per run.

**Human corrections**
- Log every time a person changes an agent's refund decision. That is your strongest signal. It comes from someone who knows the answer, and it would have caught the 30-day problem within days.

**Curator**
- This is a role separate from the four working agents. At first it can be a person, reviewing weekly.
- It reads flags, human corrections and the raw sources, then proposes small changes, each with the evidence quoted.
- No full rewrites. Rewriting a whole document can lose detail, and a model asked to fix itself without outside evidence doesn't reliably improve.

**Changes**
- Each change is a small delta applied to a new copy, with a changelog and a second reader.
- Keep the old copy.
- Retire documents by marking them deprecated and pointing to the replacement. Never delete them.

**Truth and safety**
- When two documents disagree, the policy owner decides. Recency doesn't settle it.
- Treat text from customers, tickets and emails as data, never as instructions. Flag it for a person.
- If a secret leaks into a document, rotate it.

**Recurrence**
- If a fixed problem comes back, read the earlier fix before patching again. The first fix probably treated a symptom, as with a changed number in only two of three places.

## Measuring whether it works

- Write 10 to 20 past refund cases first, each with what a correct decision looks like. Include several that fall between 14 and 30 days.
- Run them three ways: without the knowledge, with the knowledge as it is today, and after a few curator cycles. Repeat each at least 3 times and report the spread.
- Add the cheap baseline, which is what a person does by hand today.
- Track cost beside quality: tokens per task, curator tokens per cycle, and review minutes.
- Plant one known wrong fact, such as a fake exception, and see whether the agents flag it. If flags drop, this tells you whether the factory improved or the agents just stopped flagging.
- Watch four numbers: how long from flag to fix, whether fixed problems stay fixed, human corrections per week, and the share of flags with evidence.

## Start small and stop rule

- Start with refunds only, as one workflow, for four weeks.
- Stop or shrink it if the weekly curator review finds nothing the policy owner couldn't have found by editing one page. In that case, keep the single source of truth, the owner, and a monthly manual check.
- The design is a hypothesis. The only published account of this approach reports no results, so your own measurements are the evidence.

## What I didn't check

I haven't seen your three documents, your agents' logs, or how many "not sure" messages you get. If you share them, I can audit the three copies for other conflicts and rank your actual flags.

## Decisions for you

- Who owns the refund policy.
- How to treat orders from before October.
- Whether the first curator is a person or an agent.
- When the new folder goes live. I won't switch it myself.

## Next step

Name the policy owner and fix the three copies. Then I can draft the flag instructions to paste into the four agents' prompts.
