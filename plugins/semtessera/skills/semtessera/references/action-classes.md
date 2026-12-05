# The ladder: action kinds, tiers and why

The tiers are this skill's design. They are built from three outside sources: the platform's own list of actions that deserve an explicit boundary (Grok Bot documentation, read 4 December 2026), OWASP LLM06:2025 (excessive functionality, permissions and autonomy as the root causes of damaging actions) and OWASP LLM01:2025 (require human approval for high-risk actions). No study tests the ladder as a whole.

## Kinds and their starting tier

| Kind | Starting tier | Why | Narrow it by |
|---|---|---|---|
| read, search | 0 observe | No change to the world. Still a way in: what it reads can carry instructions | Read-only login, one label or folder, no credentials |
| web | 1 draft | Opening a page is untrusted input, and a URL can carry data out | Domain allow-list, no query strings built from private data |
| draft | 1 draft | Lands in a place a human reads before it leaves | Draft folder only, no attachments |
| write | 2 if reversible, else 3 | Changes something | Versioned store, undo path tested once, own scope only |
| execute | 2 if reversible, else 3 | Runs code or commands | Sandbox, no network, deny rules for rm, push, publish |
| delete | 2 if reversible, else 3 | Loses data | Soft delete, backup restored once in a test |
| send | 2 to yourself, 3 to anyone else | Leaves the organisation, cannot be recalled | Fixed template, only the address that asked, daily cap |
| publish | 3 | Public, cached, copied | Draft then human; no customer names |
| pay | 3 | Money moves | Payee allow-list, cap per action and per day |
| install | 3 | New code runs with your rights | Pinned versions, read the package, no auto-update |
| permission | 4 | Changes who can do what | Human applies; the agent prepares the change |
| legal | 4 | Accepts terms or signs | Human reads and signs |
| decision_person | 4 | Hiring, firing, credit, discipline | Human decides; see below |
| self_edit | 4 | Changes the agent's own instructions, skills, routines or rules | Draft diff, human applies |
| other | 3 | Unknown means ask | Name it, then reclassify |

## The platform's seven boundaries, mapped

Grok Bot recommends explicit boundaries for: sending messages or invitations (send, tier 3), publishing content (publish, 3), purchases and financial transfers (pay, 3), deleting or overwriting data (delete or write, 3 when irreversible), changing permissions (permission, 4), production changes (execute or write on production, 3, or 4 if it changes who can reach it) and accepting legal terms (legal, 4). Its documentation adds that an approval controls the proposed action and does not reverse work already done.

## Modifiers

1. **Irreversible means at least tier 3.** If it cannot be undone with the tools you have today, a human decides first. "Partly" counts as no until the undo path is tested.
2. **Outside text that reaches outside the team goes up one tier.** A tier 2 action steered by an email, review, page or ticket, whose audience is customers, the public or a third party (or which executes or deletes), becomes tier 3. A tier 2 action that stays inside the team (a calendar entry) keeps tier 2, with the flag and a log line: the damage is contained and reversible. This rule is a design choice that trades speed for safety; change it with a reason you can say aloud.
3. **Credentials mean tier 4.** The agent does not handle passwords or keys; it uses a vault or a secure form so the value never reaches the model (Grok Bot documentation). If your platform has no such feature, the secret does not go near the agent.
4. **Sensitive data adds a flag, not a tier.** Personal, financial and private data mean: collect the minimum, log access, no export, and count it as the private leg in the trifecta check.

## Decisions about people

Recruitment and selection, filtering applications and evaluating candidates are listed as high-risk uses of AI in Annex III of the EU AI Act, and Article 22 of the GDPR gives people the right not to be subject to a decision based solely on automated processing that has legal or similarly significant effects (texts read 4 December 2026). The skill treats these as human-only and does not state deadlines or obligations: the user must check which rules apply to them and when.

## Approval design

- The card shows the target, the scope, the exact values (amount, recipient, text) and the outside text that triggered it.
- An unanswered card is a no. A background card on Grok Bot expires after 30 minutes and the work is not done.
- A card that only says "Allow this tool call?" is not an approval, it is a speed bump: people stop reading after a handful.
- No "Always allow" for tier 3 rows. Allow rules are narrow, named and listed in the charter.

## From tier 3 to a rule

A tier 3 action can move to an automatic rule only when all of these hold: the action is narrowed (template, recipient, cap), the shadow run met the owner's target bound, the canary tests passed, the log is being read, and a kill switch exists. Write the rule in the platform's words, short and narrow ("Allow automatically: send the confirmation template to the address that made the booking request, no attachments"), never "allow everything in the browser".
