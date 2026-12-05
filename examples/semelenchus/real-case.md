# A real run of semelenchus

The request below was sent to Claude Sonnet with the `semelenchus` plugin loaded (round 3 of the evals, graded in evals/semelenchus/round-3/grades.md by the blind grader). The answer is unedited. It is one run, not a promise of what every run will say.

## Request

I want to pass the AWS Solutions Architect Associate exam on 15 March 2027. Today is 11 January 2027 and I can study 6 hours a week. So far I have watched a 25-hour video course over 4 weeks and taken notes. I have not done any practice questions, and a 65-question practice test I bought is still unopened. Make me a study plan.

## Answer

# Study plan: AWS Solutions Architect Associate, 15 March 2027

**Count (my sum, by hand):** 25 hours of video in 4 weeks is about 6.3 hours a week of input. You have 0 attempts and 0 corrections, so you've had input and no practice yet. The plan therefore adds no new video. The 54 hours you have (6 hours a week for 9 weeks) all go to attempts and corrections.

## Learning sheet

```
SKILL: pick the right AWS design for a scenario question, and justify it.
GOOD ENOUGH: you pass the real exam. I can't promise that, and no
  figure I hold predicts it. A practice-test score is only a signal.
DATE NEEDED: 15 Mar 2027 = 63 days from 11 Jan. Real hours: 6/week, ~54 total.
INPUT vs ATTEMPTS: 25 h input, 0 attempts, 0 corrections.
  Rule: no more video. Your notes are the source for recall.

JUDGE (not the course):
  1. Answer keys with explanations (practice questions).
  2. AI examiner for knowledge items. It can mark a correct answer
     wrong, so check any surprising correction in the AWS docs.
  3. Hands-on labs: it works or it doesn't. Set a billing alert first.
FIRST REAL ATTEMPT: today, 11 Jan (see the action below).

CORE LIST (actions, in order; ordered by me, check against the
official exam guide, which I haven't read in this session):
 1. Choose the secure option: IAM, roles, KMS, SG vs NACL.
 2. Make a design resilient: multi-AZ, ELB, Auto Scaling, Route 53.
 3. Pick a storage service: S3 classes, EBS, EFS, FSx.
 4. Pick a database: RDS, Aurora, DynamoDB, ElastiCache, Redshift.
 5. Lay out a VPC: subnets, NAT, endpoints, peering, VPN.
 6. Decouple a system: SQS, SNS, EventBridge, Lambda, Kinesis.
 7. Cut cost: purchase options, storage tiers, right-sizing.
 8. Choose a DR strategy from the RPO/RTO given.
 9. Eliminate wrong options in a scenario question.

WEEKLY SHAPE (3 sessions of 2 h; the 25-min block and 10-min
first attempt are conventions, not findings):
  A. New item: 10-min timed first attempt on questions, then one
     25-min study block from your notes, then a cold recall, then
     a 15-20 question set.
  B. Mixed set: old items first, then new, in unpredictable order.
  C. One small hands-on lab on that week's item, then recall of
     last week's misses.
  Every cold recall starts with a 0-100 confidence rating.

SCHEDULE: wk1 items 1-2, wk2 3-4, wk3 5-6, wk4 7-8, wk5 item 9 + mixed,
  wk6-8 mixed sets and misses only, wk9 (8-14 Mar) misses only, light.

RETURNS (gap of 11 days out of 63; the table is an interpolation,
  range 7-15): 22 Jan, 2 Feb, 13 Feb, 24 Feb, 7 Mar, plus a last
  cold recall on 14 Mar. Misses come back the next day.
  Mix confusable categories (storage, databases, load balancers).
  Interleaving helped on average but not for word lists, so learn
  service-limit lists in blocks, spaced over days.

PRACTICE TEST (65 questions, unopened): it is your only independent
  check, so don't spend it all early.
  - Day 1: first 20 questions, untimed, as the cold baseline.
  - Week 6: next 20.
  - Week 8: last 25, timed. This is the closest check you'll get.
  You need more questions than 65 for 12 corrections a week. Ask the
  AI examiner for scenario questions on the week's item, or add a second bank.

LEDGER (ledger.csv: date, item, kind, result, confidence, fix) and
  weekly decision (12/week is a convention, other numbers are starting values):
  - Cold recall <50% two weeks running: cut gaps by 1 day, focus
    on the 3 weakest items.
  - Cold recall >=90% two weeks running: lengthen gaps 1 day, next item.
  - <12 corrections/week two weeks running: more questions, fewer notes.
  - Confidence minus score >15 points: recall before any rereading.
  - Same item wrong in two weeks: change how you practise it
    (explain aloud, build it, new source), not how long.

NOT VERIFIED: the exam's current format and domain weights (check the
  official exam guide), and whether 54 hours is enough.

TODAY (15 min): close your notes, set a 10-min timer and write from
  memory how you'd choose between S3, EBS and EFS. Rate your
  confidence 0-100 first, then bring it here to be graded.
```

## Three things to know

- **Rereading notes will feel productive, but it isn't practice.** Recalling from a blank page is the measurement. It will feel bad at first, and that's expected.
- **An AI examiner is fine for "which service, why" questions.** It can't judge whether your lab actually works. That's the lab's job, and the practice test's answer key is the outside check.
- **Check the plan against the official exam guide.** If a domain is weighted heavier than I've ordered it, move the core items to match.

I can switch to the examiner and grade today's recall now. If you paste your notes' headings, I'll check the core list against them.
