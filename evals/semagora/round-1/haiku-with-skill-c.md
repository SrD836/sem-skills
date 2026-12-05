**Recommendation: do not open 12 sites next quarter.** Hold at four live sites. Open the next site only if it is funded and gated on the targets you agreed at the start. Two of your four live sites meet every target, the two newest miss all of them, and the fleet intervention rate has risen every month as sites were added.

**Mode 5 (scale gate), run by hand.** `scale_gate.py` needs monthly rows per site, and you gave me three-month averages, so I checked the thresholds directly.

| Site | Months live | Cost ≤ 4.00 | Utilization ≥ 65% | Interventions ≤ 8% | Retention ≥ 90% | Result |
|---|---|---|---|---|---|---|
| Alder | 6 | 3.55 ✓ | 71% ✓ | 5% ✓ | 94% ✓ | Pass |
| Birch | 4 | 3.90 ✓ | 66% ✓ | 7% ✓ | 92% ✓ | Pass, narrow (0.10 cost headroom, 1 point utilization) |
| Cedar | 3 | 4.60 ✗ | 62% ✗ | 11% ✗ | 85% ✗ | Fails all four |
| Dune | 1 | 5.40 ✗ | 48% ✗ | 13% ✗ | no data | Fails three; retention unmeasured |

**Numbers behind it**
- Site averages, unweighted (my calculation): cost 4.36, utilization 61.8%, interventions 9.0%, retention 90.3% (three sites with data). The unweighted averages sit on the wrong side of the targets for cost, utilization and interventions.
- Cost spread across sites is 3.55 to 5.40. The gate requires cost per job to repeat across sites, and it does not.
- Fleet interventions: 5, 5, 6, 7, 8, 8% (June to November). Your Sep–Nov fleet average is about 7.7%, below the 9.0% unweighted site mean. That gap is plausible if the large sites run cleaner, but I cannot confirm it without per-site volumes.
- The fleet is at the 8% ceiling in October and November, with no headroom.
- Pace: live sites went from 1 to 4 over June to November, three additions in five months. Twelve in one quarter is about four times that pace.
- Rough dilution check (assumption, equal volume per site): four live sites at 9% plus twelve new sites launching at the Cedar/Dune average of 12% gives a fleet rate of about 11%, well above the 8% target.
- Scope: 12 sites at 6 supervisors and 40 robots each is 72 supervisors and 480 robots, funded by a round that has not closed.

**Decision memo**
```
DECISION: hold at 4 sites; decline the 12-site plan for next quarter   Confidence: medium that the plan is unsupported; low on the economics
JOB: one completed sidewalk delivery to a restaurant customer (definition to confirm)
NUMBERS: site mean cost 4.36 (target <=4.00); utilization 61.8% (>=65%); interventions 9.0% unweighted, ~7.7% fleet Sep-Nov (<=8%); retention 90.3% (>=90%, 3 sites)
GATE: 2 of 4 live sites pass all four targets; the 2 that fail are the newest; cost does not repeat across sites
TREND: fleet interventions rose 5% -> 8% as live sites went 1 -> 4; time and site count are confounded
MODELS: not assessed; no capex, price per delivery or margin data provided
INPUT LABELS: site figures measured by you (3-month averages); fleet trend measured; dilution scenario is an assumption (equal volume, 12% for new sites)
WHAT WOULD CHANGE THIS: Cedar and Dune reaching cost <=4.00, utilization >=65% and interventions <=8% for three consecutive months; fleet interventions falling for two months while adding sites; round closed on terms that fund the next step
NOT CHECKED: monthly per-site data, per-site volumes, capex and margin, round terms, metric definitions
NEXT STEP: pull monthly per-site rows for all four sites and finance terms for one site, then decide whether to fund one more site with a written gate
```

**What I could not check**
- Monthly per-site data, so I cannot tell whether Cedar is on a path to target or has plateaued, or whether the fleet trend is driven by the new sites.
- Per-site volumes, so the cost and intervention averages are unweighted, and I cannot reconcile them exactly with the fleet figures.
- Capex, price per delivery, margin and cash burn per site. Without them, the expansion economics are unknown, and I did not estimate them.
- Whether the round closes and on what terms. Twelve sites need about 480 robots and 72 supervisors.
- Exact definitions of "intervention" and "retention" and whether the three-month window covers the same months for every site.
- Dune's retention, which is not yet measured.
- Whether "deployment is a compounding advantage" holds for your sites. Six months of data from four sites is too little to test it, and the current trend points the other way. The investor's view is an argument, not a measurement, and he has a stake in faster deployment.

**The one thing to say first in the meeting:**
"Two of our four sites meet every target we agreed, the two newest miss all of them, and our fleet intervention rate has risen from 5% to 8% as we added sites, so opening twelve sites next quarter would scale the problem before we have fixed it. We propose to hold at four, gate each next site on the agreed targets, and bring you monthly data at the next meeting."

Before the board, have the `semagora:semagora-reviewer` agent check this memo, since you will act on it.
