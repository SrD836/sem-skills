# Evidence behind semagora

Every figure the skill, the README and the post use is here, with where it came from and when it was opened. Opened means the page itself was read, not a search summary. Dates are when the page was opened (2026-12-04) unless stated. If a figure is not in this file, the skill must not use it.

The method itself (four tests, job cost, three models, scale gate) comes from one article by Jeson Lee of Savant, "Don't Sell the Robot." (X, 1 Dec 2026), plus this skill's own arithmetic. The article is a thesis by an investor, not a study: it gives no operating data of its own.

| ID | Figure | Source | Notes |
|---|---|---|---|
| E1 | Webvan spent about 30 dollars to pick and pack each 100-dollar bag of groceries and had to get that to 10 | Impact Lab, "Webvan rising from the dead", 19 Jun 2013, quoting Webvan's former CTO Peter Relan (opened) | The article says "$30 per order" and a target of "$10 to $15". The source says 30 per 100-dollar bag and 10; the 10 to 15 range was not found. |
| E2 | 70% of Webvan's fulfillment-center cost was labor picking and packing, and 70% of that time was spent walking, so 49% of cost was paying people to walk | Robotics 24/7, report on the Robotics Invest event in Boston, Mick Mountz speaking (opened) | 0.70 x 0.70 = 0.49 is Mountz's own multiplication. |
| E3 | Amazon announced it would buy Kiva Systems for 775 million dollars in cash on 19 Mar 2012; its 10-Q for the quarter ended 30 Jun 2012 gives a purchase price of 678 million | TechCrunch, 19 Mar 2012; Amazon Form 10-Q, Note 4 (both opened) | The two figures measure different things (announced price vs accounting price). The SEC filing does not explain the gap. |
| E4 | Kiva's revenue passed 100 million dollars and grew 130% in the previous year; average price per system 5 million | Mountz to CNN Money, Nov 2011, quoted by Hizook and the Boston Globe; Mountz in TechCrunch "Founder Stories", 18 Nov 2011 (the quotes opened; CNN's own page returned an error) | Self-reported by the founder. CNN 2012, as summarized on Wikipedia, also gives 1 to 2 million for a starter kit and 15 to 20 million for 1,000 robots (not opened at CNN). |
| E5 | After the purchase Kiva stopped advertising and trade shows, and no outside customer deployments were reported | SCDigest, 31 Mar 2014 (opened); Wikipedia, "Amazon Robotics" | Kiva's earlier customers included Gap, Walgreens, Staples (Wikipedia, opened). |
| E6 | Waymo: 500,000 paid rides a week across 10 US cities; 50,000 a week in May 2024 | TechCrunch, 27 Mar 2026 (opened), citing Waymo's post on X | Waymo's own figure. |
| E7 | In Austin, a separate company (Avomo) manages the Waymo-Uber fleet; in Phoenix, Moove manages Waymo's fleet | TechCrunch, "Uber's autonomous vehicle deal tracker", 1 Aug 2026 (opened) | Shows that "Waymo runs the rides itself" is not the whole story. Who keeps which share of each fare is not public in what was opened. |
| E8 | Zipline: more than 2.5 million commercial deliveries, 1 million in the last year, announced 14 Jul 2026 | Zipline press release (opened) | The company's own figure. |
| E9 | Hadrian: 1.37 billion dollars of equity, valuation 7.87 billion, announced Aug 2026; "factories-as-a-service"; aims to deliver full systems and not only precision parts | The Robot Report, 10 Aug 2026 (opened) | Company statements. |
| E10 | Uber 133.42 billion plus DoorDash 76.09 billion = 209.51 billion dollars of market value on 3 Dec 2026 | stockanalysis.com pages for UBER and DASH (opened) | The article says "nearly 200 billion". Market value moves every day; the order of magnitude holds. |
| E11 | Intuitive Surgical 2025: recurring revenue (instruments and accessories 6,018.9; service 1,572.1; operating leases 874.3 million) = 8,465.3 million, 84% of revenue; a da Vinci system sells for 0.7 to 3.1 million | Intuitive Surgical Form 10-K for 2025 (opened) | A company that sells the robot and still earns most of its revenue per use. |
| E12 | GM stopped funding Cruise's robotaxi development on 10 Dec 2024 after spending more than 10 billion dollars; Mary Barra: "there's a whole operations piece of doing that" | CNBC, 10 Dec 2024 (opened) | Running a fleet is a business of its own. |
| E13 | Jeson Lee: "founder & solo gp @ savant_vc"; Savant founded 2024, San Francisco, invests in robotics among other areas; Guild Robotics lists the Savant Lab as an office | Lee's X profile, Private Equity International profile, Guild Robotics "About" page (all opened); the article itself says "We're investors in Guild Robotics" | The author invests in the model he recommends. |

## Calculations that are this skill's own

- C1. Kiva payback in savings alone: 5,000,000 / 20 = 250,000 orders at a 20-dollar saving per 100-dollar order (the 30-to-10 gap of E1); 5,000,000 / 15 = 333,333 orders at a 15-dollar saving (the low end of the article's 10-to-15 target gap, if the target is taken as 15). It ignores financing, maintenance and the people who stay. Price per system from E4.
- C2. Uber plus DoorDash on 3 Dec 2026: 133.42 + 76.09 = 209.51 billion (E10).
- C3. Recurring share for Intuitive: 8,465.3 / total revenue = 84% as stated in the 10-K (E11).

## Not found, so not used

- The 10-to-15-dollar Webvan target range (only 10 was found).
- Any operating figure for Guild Robotics or for any "robotics-native" operator beyond the companies named above.
- How much of a Waymo fare Waymo keeps in each city.
- Any independent study comparing sold, leased, per-outcome and operated robotics on the same jobs. The skill does not claim one model beats the others in general.

## Illustrative numbers

The files in `skills/semagora/examples/` marked ILLUSTRATIVE use invented numbers to show how the scripts work. They are not market data and no claim in the skill depends on them.
