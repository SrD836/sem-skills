#!/usr/bin/env python3
"""Is a task worth automating, and how often will the schedule fire?

Two small calculations, both with the arithmetic shown.

1. Break-even (use your own numbers; nothing here is an estimate of yours):
     gross  = minutes_per_run x runs_per_week
     errors = runs_per_week x error_rate x fix_minutes
     net    = gross - review_minutes_per_week - errors
     payback weeks = setup_hours x 60 / net      (only if net > 0)
2. Schedule: runs per day = 1440 / interval minutes, per hour = 60 / interval.
   With --limits grok it also compares against the limits documented by Grok Bot on 4 Dec 2026
   (at least 5 minutes between scheduled runs, 200 runs per hour per routine, 300 per hour for all
   routines of one user, 50 routines per Bot). Other platforms have other limits: check theirs.

Usage:
  python breakeven.py --minutes-per-run 9 --runs-per-week 40 --review-minutes-per-week 60 --setup-hours 6
  python breakeven.py --minutes-per-run 9 --runs-per-week 40 --review-minutes-per-week 60 --setup-hours 6 --error-rate 0.05 --fix-minutes 20
  python breakeven.py --interval-minutes 5 --routines 12 --limits grok
Standard library only. Exit code 0, or 2 for bad input.
"""
import argparse
import sys

GROK = dict(min_interval=5, per_hour_one=200, per_hour_all=300, routines_per_bot=50)


def breakeven(a):
    gross = a.minutes_per_run * a.runs_per_week
    errors = a.runs_per_week * a.error_rate * a.fix_minutes
    net = gross - a.review_minutes_per_week - errors
    lines = ["gross  = %g x %g = %g min per week" % (a.minutes_per_run, a.runs_per_week, gross)]
    if a.error_rate and a.fix_minutes:
        lines.append("errors = %g x %g x %g = %g min per week" % (a.runs_per_week, a.error_rate, a.fix_minutes, errors))
    lines.append("net    = %g - %g - %g = %g min per week (%.1f hours)" % (gross, a.review_minutes_per_week, errors, net, net / 60.0))
    if net > 0 and a.setup_hours:
        weeks = a.setup_hours * 60.0 / net
        lines.append("payback = %g x 60 / %g = %.1f weeks" % (a.setup_hours, net, weeks))
    elif net <= 0:
        lines.append("net is not positive: the review and error time eat the saving. Do not automate this yet, or narrow it.")
    return lines


def schedule(a):
    per_day = 1440.0 / a.interval_minutes
    per_hour = 60.0 / a.interval_minutes
    lines = ["one routine every %g min = 1440 / %g = %g runs per day, %g per hour" % (a.interval_minutes, a.interval_minutes, per_day, per_hour)]
    if a.routines > 1:
        lines.append("%d such routines = %g runs per hour, %g per day" % (a.routines, per_hour * a.routines, per_day * a.routines))
    if a.limits == "grok":
        if a.interval_minutes < GROK["min_interval"]:
            lines.append("LIMIT: Grok Bot allows at least %d minutes between scheduled runs." % GROK["min_interval"])
        if per_hour > GROK["per_hour_one"]:
            lines.append("LIMIT: %g runs per hour for one routine is over %d." % (per_hour, GROK["per_hour_one"]))
        total = per_hour * a.routines
        if total > GROK["per_hour_all"]:
            lines.append("LIMIT: %g runs per hour in total is over %d (%g over). Runs past the limit fail and are not retried, "
                         "so a safety check scheduled this way can silently not run." % (total, GROK["per_hour_all"], total - GROK["per_hour_all"]))
        if a.routines > GROK["routines_per_bot"]:
            lines.append("LIMIT: %d routines on one Bot is over %d." % (a.routines, GROK["routines_per_bot"]))
    lines.append("If the work starts from an event (a new email, a webhook, a new row), an event trigger runs only when something happens.")
    return lines


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--minutes-per-run", type=float)
    ap.add_argument("--runs-per-week", type=float)
    ap.add_argument("--review-minutes-per-week", type=float, default=0.0)
    ap.add_argument("--setup-hours", type=float, default=0.0)
    ap.add_argument("--error-rate", type=float, default=0.0)
    ap.add_argument("--fix-minutes", type=float, default=0.0)
    ap.add_argument("--interval-minutes", type=float)
    ap.add_argument("--routines", type=int, default=1)
    ap.add_argument("--limits", choices=["none", "grok"], default="none")
    a = ap.parse_args(argv)
    did = False
    try:
        for v in (a.minutes_per_run, a.runs_per_week, a.interval_minutes):
            if v is not None and v <= 0:
                raise ValueError("numbers must be positive")
        if not 0 <= a.error_rate <= 1:
            raise ValueError("error-rate is a fraction between 0 and 1")
        if a.minutes_per_run is not None and a.runs_per_week is not None:
            print("\n".join(breakeven(a)))
            did = True
        if a.interval_minutes is not None:
            print("\n".join(schedule(a)))
            did = True
        if not did:
            ap.error("give --minutes-per-run and --runs-per-week, or --interval-minutes")
    except ValueError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
