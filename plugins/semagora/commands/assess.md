---
description: Decide how to sell or buy robot or AI-agent work (tool, fee per job, or operated service); screen, price a job, compare models, review an offer, gate expansion or read a thesis
argument-hint: "[screen|cost|compare|buy|gate|thesis] <file or pasted text>"
---

Use the semagora skill for this request: $ARGUMENTS

Pick the mode from the first word.
- `screen`: Mode 1. Ask for evidence on the four tests, write `answers.json`, run `screen.py`.
- `cost`: Mode 2. Define the job, build the spec, run `job_cost.py`, report the sensitivity table.
- `compare`: Mode 3. Run `compare_models.py` with `--job-cost`, move the assumptions, report the risk map.
- `buy`: Mode 4. Compare three costs per job, read the contract terms, name the vendor's other business. Hand the result to `semagora-reviewer`.
- `gate`: Mode 5. Ask for the four thresholds before opening the CSV, then run `scale_gate.py`.
- `thesis`: Mode 6. Check each factual claim against a primary source and name the author's interest.
If no mode is given, ask in one line which of the six the user needs. For anything numeric, offer to hand the work to `semagora-analyst`, and always finish with the decision memo.
