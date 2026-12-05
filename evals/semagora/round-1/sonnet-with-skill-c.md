**Mode: 5, Scale gate.** I also used a bit of Mode 6 to read the investor's thesis. I did the arithmetic by hand, not with the scripts, so I did not apply the skill's default rules for minimum sites, window and spread.

**Recommendation: do not approve 12 sites. Ask the board for a gated single step instead.** Open one site, and only move further when the next site meets all four targets you agreed at the start.

## The numbers

The targets are cost per delivery ≤ 4.00, utilization ≥ 65%, interventions ≤ 8% and retention ≥ 90%. They were agreed before this data, which is what makes them a gate.

| Site (months live) | Cost | Utilization | Interventions | Retention | Targets met |
|---|---|---|---|---|---|
| Alder (6) | 3.55 | 71% | 5% | 94% | 4 of 4, clear margin |
| Birch (4) | 3.90 | 66% | 7% | 92% | 4 of 4, thin margin |
| Cedar (3) | 4.60 | 62% | 11% | 85% | 0 of 4 |
| Dune (1) | 5.40 | 48% | 13% | no data | 0 of 3, retention unknown |

- **Birch passes narrowly.** It is 0.10 under the cost cap and 1 point over the utilization floor. The interventions cap leaves it 1 point of room.
- **Cedar misses every target.** Cost is 15% over the cap, and retention is 5 points under the floor, so restaurants are leaving.
- **Dune is one month old.** It is too early to judge, but nothing in it is encouraging.
- **Results get worse with each new site.** Cost goes 3.55, 3.90, 4.60, 5.40 in order of opening. That could be a normal ramp-up curve, or it could be the system degrading as it spreads. This data cannot tell the two apart.
- **The fleet intervention rate rose as sites were added.** It went 5%, 5%, 6%, 7%, 8%, 8% from June to November while live sites went 1, 1, 2, 3, 3, 4. At 8% it is now exactly at the cap.
- **"Compounding" has not shown up yet.** Compounding would mean each site gets easier, and so far each site has added load.

**What 12 more sites would mean:**
- **Pace.** You have opened 4 sites in about 6 months, and this plan opens 12 in about 3. That is roughly 6 times the pace, and it quadruples the fleet from 4 sites to 16.
- **Scale.** The plan needs about 72 supervisors and 480 robots.
- **Funding.** It would be financed from a round you have not closed.
- **Intervention rate.** I assumed each new site handles 22,500 deliveries a month, the current average of 90,000 / 4. This is my assumption, because you gave me no per-site volumes. Under it the fleet intervention rate becomes:

| New sites perform like | Fleet intervention rate |
|---|---|
| Alder | about 5.8% |
| Cedar | about 10.3% |
| Dune | about 11.8% |

At Cedar's or Dune's level the fleet breaks the 8% cap. The same assumed volume also puts cost in a range of about 121,000 a month better than the cap if the new sites match Alder, to about 378,000 a month worse if they match Dune. That range comes from the 12 new sites at 22,500 deliveries each, against the 4.00 cap. I can't turn it into profit or loss because I don't have your price per delivery.

## The investor's thesis

"Deployment is a compounding advantage" is an argument, not a measurement. Your own data so far shows the opposite pattern. His upside is growth, while you carry the capital, the hiring and the restaurant relationships. Ask him what his fund holds and what it gains if you open fast. That is not an accusation. It is the same question you should ask any adviser.

## Decision memo

```
DECISION: HOLD the 12-site plan; approve a gated single next step   Confidence: medium (4 sites, 3-month averages)
JOB: a delivery completed to the restaurant's acceptance without redo (definition not supplied; confirm)
NUMBERS: 2 of 4 sites meet all targets; newest 2 meet none; fleet interventions 8% (cap 8%) and rising with each site added
MODELS: not applicable; this is a scale gate, not a pricing choice
INPUT LABELS: site table and fleet series = measured by you; 22,500 deliveries per new site = my assumption
  (90,000/4); price per delivery, supervisor ratio, minutes per intervention = not given
WHAT WOULD CHANGE THIS: Cedar reaching all four targets for a full quarter; Dune reaching them by month 3-4;
  fleet intervention rate falling below 8% while sites grow; Alder's and Birch's early-month data showing
  they started as badly as Cedar and Dune (that would make this a ramp-up curve, not a decline)
NOT CHECKED: per-site volumes; early-month history of Alder and Birch; price per delivery and margin;
  why Cedar loses restaurants; round terms; whether new sites are in comparable markets
NEXT STEP: this week, pull month-by-month rows for all 4 sites since launch and plot cost and interventions by
  months live; that shows whether the worsening is ramp-up or decline
```

## What I could not check

- Whether Cedar and Dune are just on a normal ramp-up curve, since I only have 3-month averages.
- Margin, because I have costs but no price per delivery.
- Whether the markets for new sites resemble Alder's and Birch's.
- The reason restaurants leave Cedar. If it is service quality, it will repeat at scale.

## What to say first

"We set four targets before we had data. Two sites meet them and our two newest sites miss every one, so I'm asking you to approve one more site now and the next step only when the targets are met. I'm not asking for twelve."

I'd also run the reviewer subagent on this memo before the board sees it, since you will act on it. I haven't done that.
