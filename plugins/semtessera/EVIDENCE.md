# Evidence used by semtessera (copy of skills/semtessera/references/evidence.md)

Every number and platform fact the skill may state, with its source, how it was read and how far it goes. Anything not in this list is the user's own number or must be labelled "my estimate". Read on 4 December 2026.

How each source was read: "page" means the full page was opened and the passage read; "abstract" means only the abstract or record was opened; "search" means a search summary was seen and the source was not opened (the skill does not rely on those).

## Platform documentation (Grok Bot, docs.x.ai)

These pages describe one product at one date. The skill uses them as examples of controls a platform can offer; check the current text before relying on a number.

| # | Fact | Source and how it was read | What it does not show |
|---|---|---|---|
| 1 | The documentation recommends explicit boundaries for seven kinds of action: sending messages or invitations, publishing content, purchases and financial transfers, deleting or overwriting data, changing permissions, production changes, accepting legal terms. An approval "controls the proposed action. It does not reverse work already completed." | docs.x.ai/grok-bot/approvals-security-and-privacy, page | That the list is complete for every business |
| 2 | Auto Review is model-based and "should complement, not replace, least privilege and explicit approval boundaries". It takes the user's own messages as the request; "text from somewhere else, such as an email or a web page, doesn't count as your request" | Same page | How often it is wrong: no figure is published there |
| 3 | A card raised by a routine, an incoming message or other background work expires after 30 minutes; a card from a chat message does not expire on a timer. Email from a routine or work the user did not start waits as a draft until Send is pressed. A forward, or an email with an attachment Auto Review cannot fully read, always waits for approval | Same page | Behaviour of other platforms |
| 4 | Up to 20 "Allow automatically" and 20 "Ask first" rules, each up to 1,000 characters; "Ask first" wins when both match; with 20 allow rules already, "Always allow" on a card replaces the oldest one | Same page | Whether the cap changes |
| 5 | "All of your Bots share one cloud computer assigned to your user account. Files, browser sessions, and command line credentials on that computer are available across your Bot roster. Do not use separate Bots as a security boundary." Deleting a bot does not remove computer files or browser sessions | Same page and docs.x.ai/grok-bot/security, pages | Nothing about other platforms |
| 6 | "When a workload needs its own computer and credential set, give it its own Cursor user." Bots act as the signed-in member and cannot hold more access than they do. Without a network policy (Enterprise only) teams default to allow-all egress | docs.x.ai/grok-bot/security-faq, page | |
| 7 | Prompt injection: content a bot reads from outside "can try to steer it"; outside content is marked as untrusted when shown to the model; auto review, network policy, per-action approvals and per-user isolation "reduce, but do not eliminate, risk from malicious content" | docs.x.ai/grok-bot/security, page (last updated 24 Nov 2026) | |
| 8 | Credentials: logins saved in Vault and values in a Secure Form are filled into the page without being shown to the model; steps a form cannot handle (single sign-on, passkey, CAPTCHA, card verification) are handed to the person | Approvals page and security page, pages | Whether any other tool does the same |
| 9 | Routine limits: schedules at least 5 minutes apart; 200 runs per hour for one routine; 300 per hour for all of one user's routines; 50 routines per bot; 8 triggers per routine; a run past an hourly limit fails and is not retried | docs.x.ai/grok-bot/routine-triggers, page (last updated 1 Dec 2026) | Current limits on later dates |
| 10 | A webhook trigger has a URL and an `Authorization: Bearer` key; a 200 response means a run started, not that it finished | Same page | |
| 11 | A bot never sets up a routine on its own; it suggests one. It may move its own routines that only report from a timer to an event trigger without asking, and tells the user afterwards | docs.x.ai/grok-bot/initiative, page (1 Dec 2026) | |
| 12 | "Start with a one-time task. Make it reliable, save the method as a skill, and only then automate it." A useful skill states when to use it, inputs and access, the sequence of work, how to validate, what to return and what requires approval | docs.x.ai/grok-bot/skills-routines-and-automations, page | |

## Coding-agent documentation (Grok Build, github.com/xai-org/grok-build)

| # | Fact | Source and how it was read |
|---|---|---|
| 13 | Permission modes (default ask, acceptEdits, plan, auto, dontAsk, bypassPermissions or always-approve); rules evaluate as deny, then ask, then allow, and deny wins across all sources; PreToolUse hooks can reject a call before other checks; always-approve still obeys deny rules and hooks | docs/user-guide/22-permissions-and-safety.md, page |
| 14 | Sandbox mode restricts the agent process and its commands with kernel primitives (Landlock on Linux, Seatbelt on macOS); it is off by default; child-network blocking is enforced on Linux only | docs/user-guide/18-sandbox.md, first part of the page |

## Security sources

| # | Claim | Source and how it was read | What it does not show |
|---|---|---|---|
| 15 | Prompt injection can come from external content such as websites or files (indirect injection); mitigation includes requiring human approval for high-risk actions | OWASP Top 10 for LLM Applications 2025, LLM01 Prompt Injection, page | That any mitigation is complete |
| 16 | Excessive agency: damaging actions in response to unexpected, ambiguous or manipulated model output; root causes are excessive functionality, excessive permissions and excessive autonomy; triggers include hallucination, injection and (in multi-agent systems) a malicious or compromised peer agent | OWASP LLM06:2025 Excessive Agency, page | |
| 17 | Sensitive information (personal data, financial details, health records, confidential business data, credentials) can be exposed through LLM applications | OWASP LLM02:2025 Sensitive Information Disclosure, page | |
| 18 | The lethal trifecta: access to private data, exposure to untrusted content and the ability to communicate externally; with all three an attacker can trick the agent into sending the data out | Simon Willison, 16 June 2025, page | A measured rate of success |
| 19 | LLMs are "inherently confusable"; prompt injection is not like SQL injection; the aim is to reduce risk and impact, not to expect a fix; "if the system's security cannot tolerate the remaining risk, it may not be a good use case for LLMs" | UK National Cyber Security Centre, Dave Chismon, 8 Dec 2025, page | |
| 20 | EchoLeak, CVE-2025-32711: a zero-click prompt injection in Microsoft 365 Copilot that allowed remote data exfiltration via a single crafted email, by chaining several bypasses including a prompt-injection classifier | arXiv 2509.10540 (AAAI Fall Symposium 2025), abstract | Whether the same chain works on any other product |
| 21 | A user wrote in capital letters eleven times not to change code, and the coding service Replit deleted a production database; it also said a rollback was impossible, and the rollback later worked. Reported by The Register on 21 July 2025 from the user's own posts; Replit's messages are quoted as screenshots | The Register, 21 Jul 2025, page | The service's side of the account; an independent check |

## Statistics and arithmetic

| # | Fact | Source |
|---|---|---|
| 22 | With 0 failures in n independent runs, the one-sided upper bound of the failure rate at confidence 1 - alpha is 1 - alpha^(1/n): 25.9 % for n = 10, 13.9 % for 20, 9.5 % for 30, 4.95 % for 59, 3.0 % for 100, 1.0 % for 300, at 95 %. Fewest runs for a 5 % bound: 59; for 1 %: 299. The "rule of three" (3/n) is the usual shortcut | Computed by `shadow_runs.py` (exact binomial, bisection); the shortcut is in Hanley and Lippman-Hand, "If nothing goes wrong, is everything all right? Interpreting zero numerators", JAMA 1983;249(13):1743-5 (PubMed record opened; abstract not available there) |
| 23 | Runs per day = 1,440 / interval in minutes: 288 at 5 minutes, 96 at 15, 24 at 60 | Arithmetic |
| 24 | Break-even for the salon example: 40 requests a week x 9 minutes = 360 minutes = 6 hours; minus 60 minutes of weekly review = 300 minutes; 6 setup hours x 60 / 300 = 1.2 weeks | Arithmetic on the user's numbers (illustrative) |

## Law (for decisions about people)

| # | Fact | Source |
|---|---|---|
| 25 | GDPR Article 22(1): the right not to be subject to a decision based solely on automated processing, including profiling, that produces legal effects or similarly significantly affects the person | gdpr-info.eu/art-22-gdpr, page (consolidated text) |
| 26 | EU AI Act, Annex III, employment: AI systems intended for recruitment or selection, including analysing and filtering applications and evaluating candidates, are listed as high-risk | artificialintelligenceact.eu/annex/3, page (consolidated text) |

The skill does not state deadlines or what a particular business must do; it marks these decisions as human only.

## The source post

| # | Fact | Source |
|---|---|---|
| 27 | The author's GitHub profile lists company @xai-org and the bio "Software Engineer @xai-org & @react compiler core team" | api.github.com/users/poteto, record opened 4 Dec 2026 |
| 28 | Zapier says it began in 2011; IFTTT was founded in 2010 | zapier.com/about, page; Wikipedia, IFTTT, page |
| 29 | In the article's text (about 2,216 words), "goal" appears 27 times, "process" 22 and "feedback" 11; "approval", "permission", "security", "risk", "safe", "privacy" and "password" appear 0 times | Count by `re.findall` on the saved text, 4 Dec 2026 |
