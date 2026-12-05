---
description: Plan a week of posting on X and check growth advice against the published code (run as /semcadence:plan-week)
argument-hint: "[hours per week] [path to posts CSV or pasted thread]"
allowed-tools: Read, Bash, Glob, Grep
---
Use the semcadence skill for this request: $ARGUMENTS

If the arguments give hours and a CSV of posts (title, views, bookmarks), run the ranking first. If they contain a pasted thread of advice, run the claim check first. Ask only for what is missing from this list: hours per week, followers, the last 8 to 30 posts with views and bookmarks. Follow the skill's output format. If your host can run subagents, hand the finished plan to the `semcadence-reviewer` agent and fix every item it marks as a failure; if it cannot, or the agent cannot read the evidence file, review the plan yourself against the same checks. Answer only when the work is complete.
