#!/usr/bin/env python3
"""Split the hours you really have into a week of posting on X, and check the sum.

Usage:
  python week_plan.py --hours 5
  python week_plan.py --hours 2 --week 2        # with under 4 hours the pillar piece is every second week
  python week_plan.py --hours 3 --format json

Rules built in (see references/worksheets.md):
- A pillar piece (Article or teaching video) is drafted and published inside one week when you have 4
  hours or more. With less, it takes two weeks: odd weeks draft it, even weeks package and publish it.
- The pillar piece is published early in the week, because a post is dropped from the For You feed
  after about 48 hours and you want those 48 hours to fall on days people are online.
- Quotes and replies need a slot of their own, and the plan ends with a short review.
The minutes always add up to exactly the hours given. Standard library only.
"""
import argparse
import json
import sys

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# share of the week per activity, by kind of week
SHARES = {
    "weekly":    {"pillar_draft": .21, "pillar_pack": .14, "test_idea": .00, "short_posts": .25, "quotes": .15, "replies": .12, "rerun": .06, "review": .07},
    "draft":     {"pillar_draft": .40, "pillar_pack": .00, "test_idea": .00, "short_posts": .20, "quotes": .13, "replies": .12, "rerun": .05, "review": .10},
    "pack":      {"pillar_draft": .00, "pillar_pack": .25, "test_idea": .10, "short_posts": .25, "quotes": .15, "replies": .13, "rerun": .05, "review": .07},
}
LABEL = {
    "pillar_draft": "Pillar piece: draft",
    "pillar_pack": "Pillar piece: title, cover, first line, publish",
    "test_idea": "Test next pillar idea as a short post",
    "short_posts": "Short posts (write and schedule)",
    "quotes": "Quote posts that are taking off, adding something",
    "replies": "Reply to people in your niche",
    "rerun": "Rerun your best idea older than 2 months, new first line",
    "review": "Review: bookmarks per view, log, next week",
}
# (day index, activity key, fraction of that activity)
LAYOUT = [
    (0, "short_posts", 0.40), (0, "test_idea", 0.50),
    (1, "pillar_draft", 0.60), (1, "test_idea", 0.50),
    (2, "pillar_pack", 0.40), (2, "short_posts", 0.30),
    (3, "quotes", 0.60), (3, "replies", 0.50),
    (4, "quotes", 0.40), (4, "rerun", 1.00), (4, "short_posts", 0.30),
    (5, "replies", 0.50),
    (6, "review", 1.00),
]


def r5(x):
    return int(round(x / 5.0)) * 5


def plan(hours, week=1):
    total = int(round(hours * 60))
    if total < 30:
        raise ValueError("under 30 minutes a week is not enough to plan; do one short post and one reply")
    kind = "weekly" if hours >= 4 else ("draft" if week % 2 == 1 else "pack")
    mins = {k: r5(total * v) for k, v in SHARES[kind].items()}
    mins["short_posts"] += total - sum(mins.values())  # close the gap so the sum is exact
    entries, used, last = [], {k: 0 for k in mins}, {}
    for i, (d, key, frac) in enumerate(LAYOUT):
        last[key] = i
    for i, (d, key, frac) in enumerate(LAYOUT):
        m = mins[key]
        part = m - used[key] if last[key] == i else r5(m * frac)
        part = max(0, min(part, m - used[key]))
        used[key] += part
        if part:
            entries.append({"day": DAYS[d], "activity": LABEL[key], "minutes": part})
    return {"hours": hours, "total_minutes": total, "kind": kind, "entries": entries,
            "sum": sum(e["minutes"] for e in entries)}


def render(p):
    out = ["Week plan for %g hours (%d minutes). %s" % (
        p["hours"], p["total_minutes"],
        {"weekly": "Pillar piece drafted and published this week.", "draft": "Draft week: write the pillar piece, publish it early next week.", "pack": "Package-and-publish week: title, cover, first line, publish; test the next idea as a short post."}[p["kind"]]),
        "", "| Day | Activity | Minutes |", "|---|---|---|"]
    for e in p["entries"]:
        out.append("| %s | %s | %d |" % (e["day"], e["activity"], e["minutes"]))
    out += ["", "Sum: %d of %d minutes." % (p["sum"], p["total_minutes"])]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hours", type=float, required=True)
    ap.add_argument("--week", type=int, default=1)
    ap.add_argument("--format", choices=["md", "json"], default="md")
    a = ap.parse_args()
    try:
        p = plan(a.hours, a.week)
    except ValueError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    print(json.dumps(p, indent=2) if a.format == "json" else render(p))
    return 0 if p["sum"] == p["total_minutes"] else 1


if __name__ == "__main__":
    sys.exit(main())
