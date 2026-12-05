#!/usr/bin/env python3
"""triage.py: sort a list of tasks into DELEGATE, DELEGATE_WITH_GATES, DRIVE or BY_HAND.

Standard library only (Python 3.8+). Read-only.

Usage:
    python triage.py tasks.csv [--capacity HOURS_PER_WEEK] [--json]

CSV columns (header required, in any order):
    task            short name
    cost_wrong      1 to 5. 1 = throwaway, 5 = money, data, safety or reputation at stake
    verify          1 to 5. 1 = a test or a run proves it in minutes without trusting the agent,
                    5 = only a slow, deep read can tell
    future_contact  1 to 5. 1 = nobody will ever need to understand it, 5 = you or your team will
                    debug and extend it all the time
    learning        y or n. y = you need to learn this (new library, new domain)
    sandboxed       y or n. y = damage stays inside a sandbox and everything is reversible
    hours           optional, hours the task is expected to take
The rule is the "vibe limit" of the essay "Resisting Cognitive Surrender" (Kunal, 2026) written down.
It is a decision aid and a hypothesis to test, not a result of research. Change a rule in decide() if your
context differs, and say so in the sheet.

Order of the rules (the first that matches wins):
    1  learning = y                           -> DRIVE
    2  cost_wrong = 5 and verify >= 4         -> BY_HAND
    3  sandboxed = y, cost_wrong <= 2,
       future_contact <= 3                    -> DELEGATE
    4  future_contact >= 4                    -> DRIVE
    5  cost_wrong >= 4 and verify >= 3        -> DRIVE
    6  cost_wrong <= 2, verify <= 2,
       future_contact <= 2                    -> DELEGATE
    7  everything else                        -> DELEGATE_WITH_GATES
Exit code: 0 ok, 2 input error.
"""
import argparse
import csv
import json
import sys

CLASSES = ["BY_HAND", "DRIVE", "DELEGATE_WITH_GATES", "DELEGATE"]
WHY = {
    "BY_HAND": "costly if wrong and hard to check: do it yourself",
    "DRIVE": "you steer every decision: small steps, you type or edit, the agent explains",
    "DELEGATE_WITH_GATES": "hand it over only with a deterministic check, a metric you read and a rollback",
    "DELEGATE": "cheap to lose and cheap to check: hand it over",
}


def _int(row, key, lineno):
    try:
        v = int(str(row[key]).strip())
    except (KeyError, ValueError):
        raise ValueError("line %d: %s must be a whole number from 1 to 5" % (lineno, key))
    if not 1 <= v <= 5:
        raise ValueError("line %d: %s must be from 1 to 5, got %d" % (lineno, key, v))
    return v


def _yn(row, key, lineno):
    v = str(row.get(key, "")).strip().lower()
    if v in ("y", "yes", "s", "si", "sí", "true", "1"):
        return True
    if v in ("n", "no", "false", "0"):
        return False
    raise ValueError("line %d: %s must be y or n" % (lineno, key))


def decide(cost, verify, contact, learning, sandboxed):
    """Return (class, rule number)."""
    if learning:
        return "DRIVE", 1
    if cost == 5 and verify >= 4:
        return "BY_HAND", 2
    if sandboxed and cost <= 2 and contact <= 3:
        return "DELEGATE", 3
    if contact >= 4:
        return "DRIVE", 4
    if cost >= 4 and verify >= 3:
        return "DRIVE", 5
    if cost <= 2 and verify <= 2 and contact <= 2:
        return "DELEGATE", 6
    return "DELEGATE_WITH_GATES", 7


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError("the file has no rows")
    need = {"task", "cost_wrong", "verify", "future_contact", "learning", "sandboxed"}
    missing = need - set(rows[0].keys())
    if missing:
        raise ValueError("missing columns: " + ", ".join(sorted(missing)))
    out = []
    for i, r in enumerate(rows, start=2):
        c, v, f = _int(r, "cost_wrong", i), _int(r, "verify", i), _int(r, "future_contact", i)
        l, s = _yn(r, "learning", i), _yn(r, "sandboxed", i)
        hours = None
        if (r.get("hours") or "").strip():
            try:
                hours = float(r["hours"])
            except ValueError:
                raise ValueError("line %d: hours must be a number" % i)
        cls, rule = decide(c, v, f, l, s)
        out.append({"task": r["task"].strip(), "cost_wrong": c, "verify": v, "future_contact": f,
                    "learning": l, "sandboxed": s, "hours": hours, "class": cls, "rule": rule})
    return out


def summarise(items, capacity=None):
    counts = {k: sum(1 for i in items if i["class"] == k) for k in CLASSES}
    res = {"n": len(items), "counts": counts}
    if all(i["hours"] is not None for i in items) and items:
        by = {k: round(sum(i["hours"] for i in items if i["class"] == k), 2) for k in CLASSES}
        total = round(sum(by.values()), 2)
        mine = round(by["BY_HAND"] + by["DRIVE"], 2)
        res["hours"] = by
        res["hours_total"] = total
        res["hours_yours"] = mine
        res["share_yours"] = round(100.0 * mine / total, 1) if total else 0.0
        if capacity:
            res["utilisation_pct"] = round(100.0 * mine / capacity, 1)
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tasks")
    ap.add_argument("--capacity", type=float, help="hours per week you can spend on tasks you do or steer yourself")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        items = load(a.tasks)
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    s = summarise(items, a.capacity)
    if a.json:
        print(json.dumps({"items": items, "summary": s}, indent=2))
        return 0
    order = {k: n for n, k in enumerate(CLASSES)}
    print("%-46s %-20s %s" % ("task", "class", "rule (C=cost, V=verify, F=future contact)"))
    for i in sorted(items, key=lambda x: (order[x["class"]], x["task"])):
        flags = "C%d V%d F%d%s%s" % (i["cost_wrong"], i["verify"], i["future_contact"],
                                      " learning" if i["learning"] else "", " sandboxed" if i["sandboxed"] else "")
        print("%-46s %-20s rule %d, %s" % (i["task"][:46], i["class"], i["rule"], flags))
    print()
    for k in CLASSES:
        print("%-20s %d  %s" % (k, s["counts"][k], WHY[k]))
    if "hours" in s:
        print()
        print("hours by class: " + ", ".join("%s %g" % (k, s["hours"][k]) for k in CLASSES))
        print("hours you do or steer yourself (BY_HAND + DRIVE): %g of %g = %.1f %%" % (s["hours_yours"], s["hours_total"], s["share_yours"]))
        if "utilisation_pct" in s:
            print("against your capacity of %g hours: %.1f %%" % (a.capacity, s["utilisation_pct"]))
            if s["utilisation_pct"] > 100:
                print("OVER CAPACITY: more work needs your hands than you have hours. Cut scope or accept more gates, on purpose.")
    print()
    print("These classes are a decision aid built from one essay's rule of thumb, not a research result.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
