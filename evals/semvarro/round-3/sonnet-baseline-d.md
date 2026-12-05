# Making the agents' policy knowledge self-correcting

Your 30-day vs 14-day problem is a **drift** problem. The same fact is copied in three places, and nothing forces the copies to agree. The fix has two parts: remove the copies, then add a feedback loop for whatever still goes wrong.

## 1. Make one source of truth

- **Pick one canonical policy record.** Notion is the natural choice, since people already edit it. Give it structured fields, not prose only: `return_window_days: 14`, `effective_date: 2025-10-01`, exceptions, and the owner.
- **Take the policy out of the agents' prompt.** Keep only behavior in the prompt, such as "look up the current policy before deciding, and cite it." Agents then fetch the policy at runtime through a tool or retrieval call. Updating Notion updates all 4 agents at once.
- **Generate the public FAQ from the same record**, or at least a build step that pulls the numbers from it. Nobody should type "14 days" by hand in a second place.
- **Version the policy and log the version.** Each refund decision records which policy version and effective date the agent used. Refunds for orders placed before a change can then be handled correctly, and an audit shows exactly why a decision was made.

This alone would have prevented the October incident.

## 2. Catch drift automatically

- **Run a consistency check on a schedule**, for example nightly. It extracts the key numbers (window, fees, exclusions) from the Notion page, the FAQ and any agent instructions, and alerts if they differ. A small script, or an LLM comparison with a structured output, is enough.
- **Keep a golden test set** of 20–50 refund scenarios with known correct answers, such as "day 20, unopened item → decline". Run it whenever the policy or a prompt changes. It would have failed the day you moved to 14 days.
- **Add an owner and a review date** to the policy. A change to the policy should trigger a checklist: update the record, regenerate the FAQ, rerun the tests.

## 3. Use "I am not sure about the policy" as a signal

That phrase is useful data. Don't let it end in a vague reply:

- **Make the agent escalate in a structured way.** When unsure, it routes the case to a human and logs `{question, what it retrieved, why unsure}`.
- **Review those logs weekly.** Each entry is one of three things: a gap in the policy (write the rule), a retrieval failure (fix the docs or search), or a conflict between sources (fix the drift).
- **Capture human overrides.** When a human changes an agent's refund decision, record the reason. Repeated overrides on the same pattern mean the policy or the instructions need updating.
- **Add each resolved case to the golden test set.** The system then gets harder to regress over time.

## 4. What not to do

Don't let agents rewrite the policy themselves from conversations. That makes mistakes spread. Agents should propose changes, such as "this question keeps coming up and the policy is silent", and a human should approve them in the canonical record.

## Suggested order

1. **This week:** make Notion canonical, move the policy out of the prompt into a lookup, and fix the FAQ.
2. **Next:** add the nightly consistency check and the golden test set.
3. **Then:** add structured escalation logging and a weekly review.

If you tell me how the agents are built (framework, whether they have tool or retrieval access), I can sketch the lookup tool and the consistency check concretely.
