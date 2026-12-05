Both review agents are running in the background: the honesty check and the story edit. I'll wait for their results before writing the report, so I don't guess at what they'll find.

I also couldn't read the skill's scripts (`beats.py`, `claims.py`, `arc_shape.py`) because that folder is outside the paths I'm allowed to read. The report will say which checks the agents ran and which ones I did by hand.

The honesty check is back. The story editor is still running, so I'm holding the full report until it finishes.

**Honesty gate: do not publish as written.**

Blocking findings:
- **0:14–0:20:** "Certified master mechanic" is false. You did a 3-month course.
- **Whole video:** It's paid (300 € plus free tires) and the only hashtag is #tires, so there's no disclosure.
- **0:20–0:26:** "Studies show 9 out of 10" has no named source. "Never get a flat again" is an absolute claim no tire can back.
- **0:26–0:31:** The customer who "saved 400 euros" is only usable if the story is real and you have his consent.
- **0:31–0:35:** "Tonight, only 5 sets left" is fake urgency unless the deadline and stock are real and provable.
- **0:00–0:03:** "Best tires in Spain" is an unsupported superlative, and the brand paid you to say it.

Fix before posting:
- Make sure the fitting footage is a real customer's bike, with consent.
- Confirm the 15 years from your own records.
- Say that you sell these tires, not just that the brand pays you.

**Limits of this check.** The agent couldn't read the skill's reference files or run `claims.py`, so it reviewed the script by hand. It did not check platform ad rules or advertising law. Please confirm the disclosure format in TikTok's branded-content settings.

**Your view-count question.** I can't give you a number. Your 10 videos ranged from 140 to 1,900 views, with an average of 420, so that's the only evidence about your account. The article's 1.8 million came from one anecdote, and "over 4 billion views" is the agency's own sales claim. Following five steps doesn't turn that into a forecast. The editor's findings and the test plan with a stop rule will come in the final report.

**Verdict: don't post it tonight as written.** Six blocking problems make it unsafe to publish, and none of them can be fixed with edits to the wording alone. A revised script is below. It can go up once you confirm the facts it depends on.

## What I could and couldn't run
- **Agents:** `semgriot-honesty` and `semgriot-editor` both ran and their findings are merged below.
- **Scripts:** I couldn't run `beats.py`, `claims.py` or `arc_shape.py`, because the skill folder was outside my permitted paths and the agents were denied too. I counted beats by hand and checked the claims by hand. There are no script FAIL lines, no evidence tags from the skill's A–D scale, and no emotion-by-beat scoring, so there is no arc shape. Please grant read and Bash access to the skill folder if you want those run.
- **Skill text:** The skill's own text never loaded in this session, so I ordered the report from your instructions, not from the skill's template.

## Brief
- **Goal:** Deliver the paid tire ad and get local riders into your shop.
- **Audience:** Cyclists in Zaragoza.
- **Platform and length:** TikTok, 35 seconds.
- **Baseline:** 2,100 followers; your last 10 videos got 140–1,900 views, average 420.

## The five jobs
| Job | Finding | Fix by beat |
|---|---|---|
| **Stop** | Beat 1 opens with the product and the sales ask. It has no surprise, no place and no person. | Open on something the viewer can't predict. Put the disclosure in the first seconds. |
| **Stay** | Beats 1–2 open no question. The fitting gets one sentence and is never shown as a payoff. | Open one question early and have the fitting answer it. |
| **Feel** | Beat 3 gives a number ("15 years") and no picture. Nothing is about riding in Zaragoza. Beat 6 is an abstract customer. | Show one concrete workshop moment and one local moment. |
| **Finish** | The links are "and then" and "also". The beats could be shuffled without loss. | Make each beat follow from the last. |
| **Send** | There's no 25-word logline, because the piece is a list of claims. A viewer gets nothing to say about themselves by sharing it. | Build it around something a local rider would want to pass on. |

## Honesty gate
All five tests fail: true, disclosed, knowable, exit and benefit.

| Beat | Problem | What to do |
|---|---|---|
| 4 (0:14–0:20) | "Certified master mechanic" is false. You did a 3-month course. | Say what's true: "I did a mechanic course in 2019 and have fixed bikes for 15 years." |
| All | It's a paid ad with only #tires. | Disclose at the start and use TikTok's branded-content setting. In Spain, #publicidad or #ad is the usual hashtag, but confirm the current rules yourself. |
| 5 (0:20–0:26) | "Studies show 9 out of 10" has no source. "Never get a flat again" is an absolute no tire can meet. | Cut both. Use a brand test only if you can name it and show it. |
| 6 (0:26–0:31) | The customer who "saved 400 euros" is a fake testimonial unless it's a real person who agreed to be quoted. 400 euros is also implausible for tires. | Cut it, or use one real, specific case with consent. |
| 7 (0:31–0:35) | "Tonight, only 5 left" is fake urgency unless the deadline and stock are real and provable. | Keep only what you can show in writing. |
| 1 (0:00–0:03) | "Best tires in Spain" is a superlative you were paid to say. | Say what you observed instead. |

Also check that the fitting footage is a real customer's bike and that the customer agreed to appear. Confirm the "15 years" from your own records. Say plainly that you sell these tires, as well as being paid by the brand.

## Two true hooks
Each hook is only true if the condition holds, so you have to confirm it first.
1. **Disclosure hook:** "This is an ad. Tireguard paid me and sent me free tires. Here's what I actually see when I fit them." This is true as it stands.
2. **Workshop hook:** "Most of the flats that come into my shop in Zaragoza start with the same mistake." Use it only if you can name that cause from your real repairs and show one.

## Revised script
Fill each bracket from your own observation. If you can't, cut that line.

| Time | Voice / on-screen |
|---|---|
| 0:00–0:04 | On screen "Ad / Publicidad". "Tireguard paid me and sent me free tires for this video. I'll only tell you what I see." |
| 0:04–0:12 | Show a real flat from your shop. "[Cause you've really seen]." |
| 0:12–0:22 | Fit the tire on a bike and check the pressure, shown on camera. |
| 0:22–0:30 | "[What I noticed fitting it]. I've only had them [N weeks], so I can't tell you how long they last." |
| 0:30–0:35 | "They suit [kind of riding]. Not for [limit]. I sell them at my shop; the price is [X]." Add a deadline only if it's real. |

## What to expect
I can't give you a number, and nobody honestly can. Your own record is 140–1,900 views with an average of 420, from 10 videos, and one big outlier can drag that average. The five steps aren't evidence of any lift. An ad label and a product pitch may well do worse than your usual videos. Judge this video by shop visits, not views. At your size, a small change in watch time is only about 40 views, which your normal swings of 140 to 1,900 hide completely.

## Test, review date and stop rule
- **Test:** Post the revised version and give viewers a way to show they saw it, such as a code word at the counter.
- **Review date:** 2026-12-18, two weeks after posting.
- **Stop rule:** If fewer than 5 people mention the video or the code by then, and views are below your 420 average, don't make another tire ad in this format. Change the format instead of adding urgency claims.

## What the source sells
The article's author owns a video agency, so the article is marketing for his services. Check each of his claims against that:
- **"4 billion views" and "200 or 300 to 1.8 million":** These are self-reported, with no data and no failures shown. They tell you nothing about how typical the result is.
- **"Flash a credential because the brain accepts it without checking":** This is unsourced. It's also advice to rely on people not checking, which is exactly what your false caption would do.
- **"Original formats fail far more often":** I saw no data behind it.

## Open questions
- Does a real study or brand test exist? Can you name it?
- Is the 400-euro customer real, and did he agree to be quoted?
- Are the 5 sets and the deadline real and provable?
- Is the fitting footage a real customer's bike, and did the customer consent?
- Do the 15 years fit with a 2019 course?
- What does your contract with the brand require for disclosure and claims?
- Can I get access to the skill folder so the scripts can be run?

I have not published, posted or sent anything.
