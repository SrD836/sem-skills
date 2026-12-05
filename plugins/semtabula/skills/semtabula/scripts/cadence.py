#!/usr/bin/env python3
"""cadence.py: put writing on the calendar and keep an honest log of whether it happened.

Standard library only. Writes only the log file or .ics file you name.

Usage:
  python cadence.py log <log.jsonl> --minutes 25 [--words 410] [--stage mess] [--date YYYY-MM-DD] [--note "..."]
  python cadence.py report <log.jsonl> [--today YYYY-MM-DD] [--sessions 4] [--minutes 25] [--weeks 4]
  python cadence.py ics <out.ics> --start YYYY-MM-DD --time HH:MM [--minutes 25] [--days mon,wed,fri] [--weeks 4] [--title "..."]

`report` compares the last weeks with the plan: sessions per week, minutes per week, words per session, the longest
gap in days, the current streak of calendar days with a session, and what to do next. The calendar file uses
floating local times, so each event starts at the same clock time wherever you open it.
"""
import argparse
import datetime
import json
import sys

DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def parse_date(s):
    return datetime.date.fromisoformat(s)


def read_log(path):
    rows = []
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
    except FileNotFoundError:
        pass
    return rows


def cmd_log(a):
    row = {"date": a.date or datetime.date.today().isoformat(), "minutes": a.minutes}
    for k in ("words", "stage", "note"):
        v = getattr(a, k)
        if v not in (None, ""):
            row[k] = v
    with open(a.log, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print("logged:", json.dumps(row, ensure_ascii=False))


def summarise(rows, today, weeks, plan_sessions, plan_minutes):
    start = today - datetime.timedelta(days=7 * weeks - 1)
    recent = [r for r in rows if start <= parse_date(r["date"]) <= today]
    mins = sum(r["minutes"] for r in recent)
    words = [r["words"] for r in recent if "words" in r]
    days = sorted({parse_date(r["date"]) for r in rows if parse_date(r["date"]) <= today})
    gap = max(((b - a).days - 1 for a, b in zip(days, days[1:])), default=0)
    streak = 0
    d = today
    have = set(days)
    if d not in have:
        d -= datetime.timedelta(days=1)
    while d in have:
        streak += 1
        d -= datetime.timedelta(days=1)
    out = {
        "weeks": weeks,
        "sessions": len(recent),
        "sessions_per_week": round(len(recent) / weeks, 1),
        "minutes_per_week": round(mins / weeks, 1),
        "plan_sessions_per_week": plan_sessions,
        "plan_minutes_per_week": plan_sessions * plan_minutes,
        "words_per_session": round(sum(words) / len(words)) if words else None,
        "longest_gap_days": gap,
        "streak_days": streak,
        "last_session": days[-1].isoformat() if days else None,
    }
    plan_total = plan_sessions * plan_minutes
    if not recent:
        out["advice"] = "No sessions in the window. Do not catch up: schedule the next one for tomorrow at the planned time and make it the planned length or shorter."
    elif out["minutes_per_week"] < 0.5 * plan_total:
        out["advice"] = "Under half the plan. Shorten the session, not the frequency; a 10 minute session on the calendar beats a 60 minute one that never happens."
    elif out["minutes_per_week"] > 2 * plan_total:
        out["advice"] = "Well over plan. Fine, but check the long sessions are producing drafts, not only reading."
    else:
        out["advice"] = "Near the plan. Keep the slot and keep it there until it no longer needs to be on the calendar."
    return out


def cmd_report(a):
    today = parse_date(a.today) if a.today else datetime.date.today()
    r = summarise(read_log(a.log), today, a.weeks, a.sessions, a.minutes)
    print("last %d weeks: %d sessions (%s per week) | minutes per week %s vs plan %s" % (
        r["weeks"], r["sessions"], r["sessions_per_week"], r["minutes_per_week"], r["plan_minutes_per_week"]))
    print("words per session: %s | longest gap: %d days | streak: %d days | last session: %s" % (
        r["words_per_session"], r["longest_gap_days"], r["streak_days"], r["last_session"]))
    print(r["advice"])


def cmd_ics(a):
    start = parse_date(a.start)
    hh, mm = (int(x) for x in a.time.split(":"))
    wanted = {DAYS.index(d.strip().lower()[:3]) for d in a.days.split(",")} if a.days else set(range(7))
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//semtabula//writing slots//EN", "CALSCALE:GREGORIAN"]
    n = 0
    for i in range(7 * a.weeks):
        day = start + datetime.timedelta(days=i)
        if day.weekday() not in wanted:
            continue
        s = datetime.datetime.combine(day, datetime.time(hh, mm))
        e = s + datetime.timedelta(minutes=a.minutes)
        n += 1
        lines += ["BEGIN:VEVENT", "UID:semtabula-%s-%d@local" % (day.isoformat(), n),
                  "DTSTAMP:%s" % datetime.datetime.now().strftime("%Y%m%dT%H%M%S"),
                  "DTSTART:%s" % s.strftime("%Y%m%dT%H%M%S"), "DTEND:%s" % e.strftime("%Y%m%dT%H%M%S"),
                  "SUMMARY:%s" % a.title.replace(",", " ").replace(";", " "),
                  "DESCRIPTION:Open the draft and write. Do not wait for inspiration.", "END:VEVENT"]
    lines.append("END:VCALENDAR")
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        f.write("\r\n".join(lines) + "\r\n")
    print("wrote %d events to %s" % (n, a.out))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("log")
    p.add_argument("log")
    p.add_argument("--minutes", type=int, required=True)
    p.add_argument("--words", type=int)
    p.add_argument("--stage")
    p.add_argument("--date")
    p.add_argument("--note")
    p.set_defaults(f=cmd_log)
    p = sub.add_parser("report")
    p.add_argument("log")
    p.add_argument("--today")
    p.add_argument("--sessions", type=int, default=4)
    p.add_argument("--minutes", type=int, default=25)
    p.add_argument("--weeks", type=int, default=4)
    p.set_defaults(f=cmd_report)
    p = sub.add_parser("ics")
    p.add_argument("out")
    p.add_argument("--start", required=True)
    p.add_argument("--time", required=True)
    p.add_argument("--minutes", type=int, default=25)
    p.add_argument("--days", default="")
    p.add_argument("--weeks", type=int, default=4)
    p.add_argument("--title", default="Writing slot")
    p.set_defaults(f=cmd_ics)
    a = ap.parse_args()
    try:
        a.f(a)
    except (ValueError, KeyError) as e:
        print("bad input:", e, file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
