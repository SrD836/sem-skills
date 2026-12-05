#!/usr/bin/env python3
"""decay_audit.py: turn an inventory of things you keep up into a maintain / let-rot / review list.

Standard library only (Python 3.8+). Read-only.

Usage:
    python decay_audit.py inventory.csv [--today YYYY-MM-DD] [--budget-hours 3] [--json]

CSV columns (header required; extra columns are ignored, blanks are allowed except `item`):
    item              name of the thing
    category          body, home, money, people, work, skill, belief, system, agent, other
                      (system and agent mean checklists, automations, routines, prompts, skill files, cron jobs)
    last_touched      YYYY-MM-DD, the last time anyone looked after it
    cadence_days      how often it should be looked at (7 weekly, 30 monthly, 90 quarterly, 365 yearly)
    matters           1 to 5, "does this actually matter to me?"
    upset             1 to 5, "would I be upset if this fell apart?"
    falls_in_90d      y or n, "if nobody touches it for 90 days, does something break?"
    minutes_per_session, sessions_per_month    the smallest dose you actually plan to give it
    owner             one name (a person, or an agent id). Empty means nobody.
    expires           optional YYYY-MM-DD for keys, licences, renewals and certificates; 30 days or less left is a hard flag

Rules used (these are conventions of this skill, not laws of nature; change the flags if your case differs):
    MAINTAIN   matters >= 3 and upset >= 3, or falls_in_90d = y
    LET_ROT    matters <= 2 and upset <= 2 and falls_in_90d = n  (a decision you write down, not a drift)
    REVIEW     anything else: ask the two questions again; if both answers are no, abandon it
    status     days_since / cadence_days: OK <= 1, DUE <= 1.5, OVERDUE <= 3, ROTTING > 3
    SYSTEM_REVIEW_DUE   a system or agent item not touched for more than 90 days ("systems need systems")
    EXPIRES_SOON / EXPIRED   an `expires` date 30 days or less away, or already past
Exit code: 0 if there are no hard flags, 1 if there is any (budget exceeded, maintained item with no owner
or no cadence, ROTTING maintained item), 2 for an input error.
"""
import argparse
import csv
import datetime as dt
import json
import sys

SYSTEM_CATS = {"system", "agent"}
WEEKS_PER_MONTH = 52.0 / 12.0


def parse_date(s):
    return dt.datetime.strptime(s.strip(), "%Y-%m-%d").date()


def to_int(s, default=None):
    s = (s or "").strip()
    if not s:
        return default
    return int(float(s))


def status(ratio):
    if ratio is None:
        return "NO_CADENCE"
    if ratio <= 1:
        return "OK"
    if ratio <= 1.5:
        return "DUE"
    if ratio <= 3:
        return "OVERDUE"
    return "ROTTING"


def decide(matters, upset, falls):
    if falls == "y" or (matters is not None and upset is not None and matters >= 3 and upset >= 3):
        return "MAINTAIN"
    if matters is not None and upset is not None and matters <= 2 and upset <= 2 and falls == "n":
        return "LET_ROT"
    return "REVIEW"


def audit(rows, today, budget_hours=None):
    out, hard, load_min = [], [], 0.0
    for n, r in enumerate(rows, start=2):
        item = (r.get("item") or "").strip()
        if not item:
            raise ValueError("row %d has no item" % n)
        cat = (r.get("category") or "other").strip().lower()
        last = r.get("last_touched", "").strip()
        days = (today - parse_date(last)).days if last else None
        cad = to_int(r.get("cadence_days"))
        ratio = (days / cad) if (days is not None and cad) else None
        matters, upset = to_int(r.get("matters")), to_int(r.get("upset"))
        falls = (r.get("falls_in_90d") or "").strip().lower()[:1]
        mins, sess = to_int(r.get("minutes_per_session"), 0), to_int(r.get("sessions_per_month"), 0)
        owner = (r.get("owner") or "").strip()
        exp = (r.get("expires") or "").strip()
        days_left = (parse_date(exp) - today).days if exp else None
        decision = decide(matters, upset, falls)
        flags = []
        if decision == "MAINTAIN":
            load_min += mins * sess
            if not owner:
                flags.append("NO_OWNER")
                hard.append("%s: maintained but nobody owns it" % item)
            if not cad:
                flags.append("NO_CADENCE")
                hard.append("%s: maintained but no cadence" % item)
            if not mins or not sess:
                flags.append("NO_DOSE")
            if status(ratio) == "ROTTING":
                hard.append("%s: ROTTING (%d days, cadence %d)" % (item, days, cad))
        if days_left is not None and days_left <= 30:
            flags.append("EXPIRED" if days_left < 0 else "EXPIRES_SOON")
            hard.append("%s: %s (%+d days, %s)" % (item, "expired" if days_left < 0 else "expires soon", days_left, exp))
        if cat in SYSTEM_CATS and days is not None and days > 90:
            flags.append("SYSTEM_REVIEW_DUE")
        if decision == "LET_ROT" and days is not None and ratio is not None and ratio <= 1:
            flags.append("STILL_BEING_TENDED")
        if decision == "REVIEW":
            flags.append("ASK_AGAIN")
        out.append({"item": item, "category": cat, "days_since": days, "ratio": None if ratio is None else round(ratio, 2),
                    "status": status(ratio), "decision": decision, "owner": owner or "-", "flags": flags,
                    "minutes_per_month": mins * sess, "days_to_expiry": days_left})
    hours_week = load_min / 60.0 / WEEKS_PER_MONTH
    if budget_hours is not None and hours_week > budget_hours:
        hard.append("maintenance load %.1f h/week is over the budget of %.1f h/week" % (hours_week, budget_hours))
    return out, hours_week, hard


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--today", help="YYYY-MM-DD, default today")
    ap.add_argument("--budget-hours", type=float, help="hours per week you can spend on upkeep")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        today = parse_date(a.today) if a.today else dt.date.today()
        with open(a.csv, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        if not rows:
            raise ValueError("the file has no rows")
        res, hours, hard = audit(rows, today, a.budget_hours)
    except (ValueError, OSError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps({"today": str(today), "hours_per_week": round(hours, 2), "hard_flags": hard, "items": res}, indent=2))
        return 1 if hard else 0
    order = {"MAINTAIN": 0, "REVIEW": 1, "LET_ROT": 2}
    print("%-26s %-7s %6s %6s %-10s %-9s %s" % ("item", "cat", "days", "ratio", "status", "decision", "flags"))
    for r in sorted(res, key=lambda r: (order[r["decision"]], -(r["ratio"] or 0))):
        print("%-26s %-7s %6s %6s %-10s %-9s %s" % (r["item"][:26], r["category"][:7], "-" if r["days_since"] is None else r["days_since"],
                                                  "-" if r["ratio"] is None else r["ratio"], r["status"], r["decision"], ",".join(r["flags"])))
    n = lambda d: sum(1 for r in res if r["decision"] == d)
    print("\nMAINTAIN %d, REVIEW %d, LET_ROT %d. Planned upkeep for MAINTAIN items: %.1f h/week%s." % (
        n("MAINTAIN"), n("REVIEW"), n("LET_ROT"), hours,
        "" if a.budget_hours is None else " (budget %.1f h/week)" % a.budget_hours))
    if hard:
        print("\nHARD FLAGS")
        for h in hard:
            print("  - " + h)
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main())
