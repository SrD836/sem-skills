#!/usr/bin/env python3
"""loop_metrics.py: is the knowledge loop closing? Reads the event log and prints a few numbers.

Standard library only (Python 3.8+). It changes nothing.

Usage:
  python loop_metrics.py <events.jsonl> [--today YYYY-MM-DD] [--runs N] [--json]

--runs N: how many agent runs happened in the period (your own count). Without it, flags per run cannot be computed.

What it reports:
  * flags by status and kind, open flags and their median age, median days from flag to fix;
  * sticking: of the flags that were fixed, how many came back later (a similar flag on the same document after the fix);
  * acceptance: fixed / (fixed + rejected + wontfix), a rough measure of how useful the flags are;
  * human corrections per ISO week next to flags and fixes, so the trend is visible.
The warning thresholds below are our rules of thumb, not measured values. Tune them to your own history.
"""
import argparse
import datetime
import json
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kf_common as kc  # noqa: E402

RECURRENCE_WARN = 0.20
OPEN_AGE_WARN_DAYS = 14
ACCEPT_WARN = 0.50


def week_of(ts):
    d = ts.date()
    y, w, _ = d.isocalendar()
    return "%d-W%02d" % (y, w)


def compute(events, today, runs=None):
    flags, corrections, resolutions = kc.fold(events)
    now = datetime.datetime(today.year, today.month, today.day, 23, 59, 59)
    by_status, by_kind = {}, {}
    for f in flags.values():
        by_status[f["status"]] = by_status.get(f["status"], 0) + 1
        by_kind[f.get("kind", "?")] = by_kind.get(f.get("kind", "?"), 0) + 1
    open_f = [f for f in flags.values() if f["status"] == "open"]
    ages = []
    for f in open_f:
        t = kc.parse_ts(f.get("ts"))
        if t:
            ages.append((now - t).total_seconds() / 86400.0)
    ttf = []
    for f in flags.values():
        if f["status"] == "fixed":
            t0, t1 = kc.parse_ts(f.get("ts")), kc.parse_ts(f.get("closed_ts"))
            if t0 and t1 and t1 >= t0:
                ttf.append((t1 - t0).total_seconds() / 86400.0)
    # Recurrence: a flag whose root was fixed before the flag was raised.
    roots_fixed, roots_recurred = set(), set()
    for f in flags.values():
        if f["status"] == "fixed" and not f.get("dup_of"):
            roots_fixed.add(f["id"])
    for f in flags.values():
        root = f.get("dup_of")
        if root and root in flags and flags[root]["status"] == "fixed":
            t_fix, t_new = kc.parse_ts(flags[root].get("closed_ts")), kc.parse_ts(f.get("ts"))
            if t_fix and t_new and t_new > t_fix:
                roots_recurred.add(root)
    closed_useful = by_status.get("fixed", 0)
    closed_not = by_status.get("rejected", 0) + by_status.get("wontfix", 0)
    weeks = {}
    for f in flags.values():
        t = kc.parse_ts(f.get("ts"))
        if t:
            weeks.setdefault(week_of(t), {"flags": 0, "corrections": 0, "fixed": 0})["flags"] += 1
        t = kc.parse_ts(f.get("closed_ts")) if f["status"] == "fixed" else None
        if t:
            weeks.setdefault(week_of(t), {"flags": 0, "corrections": 0, "fixed": 0})["fixed"] += 1
    for c in corrections:
        t = kc.parse_ts(c.get("ts"))
        if t:
            weeks.setdefault(week_of(t), {"flags": 0, "corrections": 0, "fixed": 0})["corrections"] += 1
    with_ev = sum(1 for f in flags.values() if (f.get("evidence") or "").strip())
    m = {
        "date": today.isoformat(), "flags": len(flags), "by_status": by_status, "by_kind": by_kind,
        "open": len(open_f), "median_open_age_days": round(statistics.median(ages), 1) if ages else None,
        "median_days_to_fix": round(statistics.median(ttf), 1) if ttf else None,
        "fixed_roots": len(roots_fixed), "recurred_roots": len(roots_recurred),
        "recurrence_rate": round(len(roots_recurred) / float(len(roots_fixed)), 3) if roots_fixed else None,
        "acceptance_rate": round(closed_useful / float(closed_useful + closed_not), 3) if (closed_useful + closed_not) else None,
        "corrections": len(corrections), "tainted": sum(1 for f in flags.values() if f.get("tainted")),
        "with_evidence_share": round(with_ev / float(len(flags)), 3) if flags else None,
        "flags_per_run": round(len(flags) / float(runs), 3) if runs else None,
        "weeks": dict(sorted(weeks.items())),
    }
    warns = []
    if m["recurrence_rate"] is not None and m["recurrence_rate"] > RECURRENCE_WARN:
        warns.append("Fixes are not sticking: %d of %d fixed problems came back. Read the fixes, not only the flags." % (
            len(roots_recurred), len(roots_fixed)))
    if m["median_open_age_days"] is not None and m["median_open_age_days"] > OPEN_AGE_WARN_DAYS:
        warns.append("Open flags are old (median %.0f days). The curator is not keeping up, or nobody approves." % m["median_open_age_days"])
    if m["acceptance_rate"] is not None and m["acceptance_rate"] < ACCEPT_WARN:
        warns.append("Fewer than half of the closed flags led to a fix. The flags are noisy: tighten what an agent may flag.")
    if m["with_evidence_share"] is not None and m["with_evidence_share"] < 0.8:
        warns.append("Only %d%% of flags carry evidence. The curator cannot check the rest." % round(100 * m["with_evidence_share"]))
    if not flags:
        warns.append("No flags at all. Either the knowledge is perfect or the agents are not flagging; test it with a drill.")
    m["warnings"] = warns
    return m


def render(m):
    L = ["Loop metrics at %s" % m["date"], ""]
    L.append("flags: %d (%s)" % (m["flags"], ", ".join("%s %d" % (k, v) for k, v in sorted(m["by_status"].items())) or "none"))
    L.append("kinds: " + (", ".join("%s %d" % (k, v) for k, v in sorted(m["by_kind"].items())) or "none"))
    L.append("open: %d, median age %s day(s)" % (m["open"], m["median_open_age_days"] if m["median_open_age_days"] is not None else "n/a"))
    L.append("median days from flag to fix: %s" % (m["median_days_to_fix"] if m["median_days_to_fix"] is not None else "n/a"))
    if m["recurrence_rate"] is not None:
        L.append("sticking: %d of %d fixed problems came back (%d%%)" % (m["recurred_roots"], m["fixed_roots"], round(100 * m["recurrence_rate"])))
    else:
        L.append("sticking: nothing fixed yet")
    L.append("acceptance: %s" % ("%d%% of closed flags led to a fix" % round(100 * m["acceptance_rate"]) if m["acceptance_rate"] is not None else "n/a"))
    L.append("human corrections: %d, flags with evidence: %s, tainted: %d" % (
        m["corrections"], "%d%%" % round(100 * m["with_evidence_share"]) if m["with_evidence_share"] is not None else "n/a", m["tainted"]))
    if m["flags_per_run"] is not None:
        L.append("flags per run: %s" % m["flags_per_run"])
    if m["weeks"]:
        L += ["", "week       flags  corrections  fixed"]
        for w, v in m["weeks"].items():
            L.append("%-10s %5d  %11d  %5d" % (w, v["flags"], v["corrections"], v["fixed"]))
    if m["warnings"]:
        L += ["", "Warnings (thresholds are rules of thumb):"] + ["  - " + w for w in m["warnings"]]
    L += ["", "A falling count can mean fewer problems or agents that stopped flagging. Compare it with the number of runs."]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Metrics for the knowledge loop.")
    ap.add_argument("events")
    ap.add_argument("--today")
    ap.add_argument("--runs", type=int)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if not os.path.isfile(a.events):
        print("no such file: " + a.events, file=sys.stderr)
        return 2
    events, bad = kc.read_events(a.events)
    m = compute(events, kc.today_arg(a.today), a.runs)
    print(json.dumps(m, indent=2) if a.json else render(m))
    if bad:
        print("(%d unreadable line(s) skipped)" % bad, file=sys.stderr)
    return 1 if m["warnings"] else 0


if __name__ == "__main__":
    sys.exit(main())
