The core problem is that the policy is copied into three places, so they drift. The fix is one source of truth that every agent reads at decision time, plus tests that catch disagreement before customers do.

**1. Settle the rule first.** Before editing anything, confirm the cutover logic with the business. "14 days from October" could mean 14 days from purchase for orders placed after the change date, or something else. Some of the "30-day" decisions may be correct for older orders, so check that before calling them errors.

**2. Make one structured policy the source of truth.**

```json
{
  "version": "2026-10-01.1",
  "rules": [
    { "applies_to_orders_placed_on_or_after": "2026-10-01", "return_window_days": 14 },
    { "applies_to_orders_placed_before": "2026-10-01", "return_window_days": 30 }
  ],
  "exceptions": ["damaged_on_arrival"]
}
```

- Keep Notion as the editing surface. A sync job (on Notion edit, or nightly) writes this file and regenerates the FAQ text from it.
- Give the agents a `get_return_policy(order_date)` tool that returns the applicable window, the version, and the effective date.
- Remove the day count from the agents' prompts. Instead, instruct them to call the tool and never state a return window from memory. Because all four agents call the same tool, changing the policy once updates all of them.

**3. Turn "I am not sure" into a routed event.** If the tool fails or returns no matching rule, the agent should escalate to a human queue with the case ID and log it. Count these weekly. They show you exactly where the knowledge is missing.

**4. Close the loop so the system catches its own mistakes.**

- **Log every decision** with the order date, the policy version it used, and the outcome.
- **Build a golden test set** of 30–50 refund cases, especially boundaries: day 13, 14, and 15, orders placed just before and after the cutover, and exception cases. Run it on every prompt change and nightly. A failure blocks deployment.
- **Add a consistency check** in CI: a script that extracts day counts from the prompts and FAQ and fails if they differ from `policy.json`. This would have caught the October mismatch automatically.
- **Turn human overrides into tests.** When a reviewer corrects an agent's refund decision, save that case to the golden set.

**5. Keep humans in charge of policy changes.** Agents can flag contradictions, for example "FAQ says 30 days, policy file says 14." They should not rewrite the policy or their own prompts. Self-editing refund rules is the fastest way to make the drift worse with confidence.

Once the tool, the sync, and the golden tests are in place, a future policy change becomes one edit in Notion, a test run, and a review, instead of three manual edits and hoping the agents pick it up. If you tell me what stack the agents run on, I can sketch the tool definition and the test harness.
