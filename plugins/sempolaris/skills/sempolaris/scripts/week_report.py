#!/usr/bin/env python3
"""Weekly report for a sempolaris compass: what the log shows against what the rules planned.

Usage:
    python week_report.py compass.json log.csv [--week YYYY-MM-DD] [--weeks 3] [--json]

The log is a CSV with the header `date,rule_id,minutes,note` (note is optional), one row per session done.
`--week` is any date inside the week you want (weeks run Monday to Sunday); the default is the week of the
latest date in the log. `--weeks` is how many weeks to show, ending with that one.
Standard library only. Counts and ratios only: the script never decides what the numbers mean.
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sempolaris_lib import all_rules, fmt_hours, load_compass, rule_minutes_per_week, sessions_per_week  # noqa: E402

STALL_BELOW = 0.5   # adherence under this, two weeks in a row, marks a rule as stalled
CREEP_ABOVE = 1.3   # done minutes over this multiple of the plan means the rule is eating other time


def monday(day):
    return day - dt.timedelta(days=day.weekday())


def read_log(path):
    """Return (rows, problems). A row is (date, rule_id, minutes). Bad lines are reported, never silently dropped."""
    rows, problems = [], []
    try:
        fh = open(path, encoding="utf-8", newline="")
    except OSError as exc:
        raise ValueError("cannot read the log: %s" % exc)
    with fh:
        reader = csv.DictReader(fh)
        needed = {"date", "rule_id", "minutes"}
        if not reader.fieldnames or not needed.issubset({(f or "").strip() for f in reader.fieldnames}):
            raise ValueError("the log needs the header: date,rule_id,minutes[,note]")
        for number, row in enumerate(reader, start=2):
            try:
                day = dt.date.fromisoformat((row.get("date") or "").strip())
                minutes = float((row.get("minutes") or "").strip())
                if minutes < 0:
                    raise ValueError("negative minutes")
            except ValueError:
                problems.append("line %d skipped: bad date or minutes (%r, %r)" % (number, row.get("date"), row.get("minutes")))
                continue
            rows.append((day, (row.get("rule_id") or "").strip(), minutes))
    return rows, problems


def build(compass, rows, week_start, n_weeks):
    rules = {}
    for value, rule in all_rules(compass):
        rules[rule.get("id")] = (value, rule)
    weeks = [week_start - dt.timedelta(days=7 * k) for k in range(n_weeks - 1, -1, -1)]
    unknown = sorted({rid for _d, rid, _m in rows if rid not in rules})

    def stats(rid, start):
        end = start + dt.timedelta(days=7)
        hit = [(d, m) for d, r, m in rows if r == rid and start <= d < end and m > 0]
        return len(hit), sum(m for _d, m in hit)

    report = {"week_start": week_start.isoformat(), "weeks": [w.isoformat() for w in weeks], "rules": [], "values": [],
              "unknown_rule_ids": unknown, "flags": []}
    totals = {w: 0.0 for w in weeks}
    value_minutes = {}
    for rid, (value, rule) in rules.items():
        per_session = sessions_per_week(rule.get("cadence"))
        planned_min = rule_minutes_per_week(rule)
        history = []
        for w in weeks:
            n, mins = stats(rid, w)
            adherence = None
            if per_session is not None and per_session >= 1:
                adherence = min(1.0, n / per_session)
            history.append({"week": w.isoformat(), "sessions": n, "minutes": mins, "adherence": adherence})
            totals[w] += mins
            value_minutes.setdefault((value.get("id"), w), 0.0)
            value_minutes[(value.get("id"), w)] += mins
        now = history[-1]
        entry = {"id": rid, "value": value.get("id"), "action": rule.get("action"), "cadence": rule.get("cadence"),
                 "planned_sessions": per_session, "planned_minutes": planned_min, "history": history}
        report["rules"].append(entry)
        prev = history[-2] if len(history) > 1 else None
        if per_session is not None and per_session >= 1:
            if now["adherence"] < STALL_BELOW and prev and prev["adherence"] is not None and prev["adherence"] < STALL_BELOW:
                report["flags"].append({"code": "STALLED", "rule": rid, "message":
                    "adherence under %d%% two weeks running: the swap may not be real, the dose too big or the cue wrong. Change one of the three; do not add rules." % (STALL_BELOW * 100)})
            elif now["sessions"] == 0:
                report["flags"].append({"code": "DORMANT-RULE", "rule": rid, "message": "no session this week; ask what happened before changing anything"})
        if planned_min and now["minutes"] > CREEP_ABOVE * planned_min:
            report["flags"].append({"code": "CREEP", "rule": rid, "message":
                "%d min done against %d planned: it is borrowing time from something. Check what." % (now["minutes"], planned_min)})
    seen = set()
    for value in compass.get("values") or []:
        vid = value.get("id")
        if vid in seen:
            continue
        seen.add(vid)
        mins = [value_minutes.get((vid, w), 0.0) for w in weeks]
        report["values"].append({"id": vid, "name": value.get("name") or value.get("statement"), "minutes_by_week": mins})
        if mins[-1] == 0:
            report["flags"].append({"code": "DORMANT-VALUE", "rule": vid, "message": "no minutes at all for this value this week"})
    free = compass.get("week_hours_free")
    report["budget"] = {"free_minutes": free * 60 if isinstance(free, (int, float)) else None,
                        "done_minutes_by_week": [totals[w] for w in weeks],
                        "planned_minutes": sum(rule_minutes_per_week(r) or 0 for _v, r in all_rules(compass))}
    for rid in unknown:
        report["flags"].append({"code": "UNKNOWN-RULE", "rule": rid, "message": "the log mentions a rule id that is not in the compass; fix the log or add the rule on purpose"})
    return report


def render(report):
    out = ["Week of %s (Mon-Sun), last %d weeks" % (report["week_start"], len(report["weeks"])), ""]
    out.append("%-6s %-26s %-10s %-9s %s" % ("rule", "action", "plan", "this wk", "adherence by week (oldest first)"))
    for r in report["rules"]:
        now = r["history"][-1]
        plan = "%gx%g" % (r["planned_sessions"], (r["planned_minutes"] / r["planned_sessions"]) if r["planned_sessions"] else 0) if r["planned_sessions"] else "?"
        hist = " ".join(("%3d%%" % round(h["adherence"] * 100)) if h["adherence"] is not None else "  n/a" for h in r["history"])
        out.append("%-6s %-26s %-10s %-9s %s" % (r["id"], (r["action"] or "")[:26], plan, "%d/%s" % (now["sessions"], ("%g" % r["planned_sessions"]) if r["planned_sessions"] else "?"), hist))
    out.append("")
    out.append("Minutes by value (oldest first)")
    for v in report["values"]:
        out.append("  %-6s %-34s %s" % (v["id"], (v["name"] or "")[:34], "  ".join("%d" % m for m in v["minutes_by_week"])))
    b = report["budget"]
    done = b["done_minutes_by_week"][-1]
    line = "Time: %s done this week, %s planned" % (fmt_hours(done), fmt_hours(b["planned_minutes"]))
    if b["free_minutes"]:
        line += ", %s free (%d%% used)" % (fmt_hours(b["free_minutes"]), round(100 * done / b["free_minutes"]))
    out.append("")
    out.append(line)
    out.append("")
    if report["flags"]:
        out.append("Flags")
        for f in report["flags"]:
            out.append("  %-14s %-6s %s" % (f["code"], f["rule"], f["message"]))
        out.append("")
        out.append("Change at most ONE thing this week (dose, cue or swap of one rule). Say why, and look again next week.")
    else:
        out.append("No flags. Keep the compass as it is; changing a plan that works is also a cost.")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Weekly report for a sempolaris compass.")
    ap.add_argument("compass")
    ap.add_argument("log")
    ap.add_argument("--week", help="any date inside the week to report, YYYY-MM-DD")
    ap.add_argument("--weeks", type=int, default=3, help="how many weeks to show (default 3)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if args.weeks < 1 or args.weeks > 26:
        print("--weeks must be between 1 and 26", file=sys.stderr)
        return 2
    try:
        compass = load_compass(args.compass)
        rows, problems = read_log(args.log)
        if args.week:
            try:
                week_start = monday(dt.date.fromisoformat(args.week))
            except ValueError:
                raise ValueError("--week must be a date like 2026-11-23")
        elif rows:
            week_start = monday(max(d for d, _r, _m in rows))
        else:
            raise ValueError("the log has no readable rows; pass --week")
    except ValueError as exc:
        print("sempolaris week: %s" % exc, file=sys.stderr)
        return 2
    report = build(compass, rows, week_start, args.weeks)
    report["log_problems"] = problems
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(render(report))
        for p in problems:
            print("LOG: " + p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
