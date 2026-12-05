---
type: rule
source: transcripts/session-02.md
evidence: "rollback with deployctl rollback --to previous, never git revert on main"
verified: 2026-08-15
authors: agent-a
---
# Rollback procedure

Use `deployctl rollback --to previous`. A `git revert` on main re-triggers the pipeline and doubles the outage.
Why it is true: in session 2 a revert took 14 minutes to rebuild while the rollback took 40 seconds.
