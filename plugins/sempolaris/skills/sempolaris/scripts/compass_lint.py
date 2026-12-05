#!/usr/bin/env python3
"""Lint a sempolaris compass file: are the values directions, are the rules complete, does the plan fit the week.

Usage:
    python compass_lint.py compass.json [--json]

Exit code: 0 no errors (warnings allowed), 1 at least one error, 2 the file could not be read.
Standard library only. The checks are heuristics: a warning is a question for the person, never a verdict.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sempolaris_lib import all_rules, fmt_hours, load_compass, rule_minutes_per_week, sessions_per_week  # noqa: E402

REQUIRED_RULE_FIELDS = ("action", "cadence", "minutes", "cue", "swap", "minimum_minutes")
REQUIRED_GOAL_FIELDS = ("value", "outcome", "measure", "feedback", "commitment")

VAGUE_CUES = (
    "whenever", "when i can", "when i have time", "when i have the time", "sometime", "some time", "when possible",
    "if i have time", "at some point", "when i feel like", "when motivated", "when i remember", "later",
)
EMPTY_SWAPS = ("", "nothing", "none", "n/a", "na", "-", "no", "nada")

GOAL_PATTERNS = (
    (re.compile(r"\bby\s+(?:the\s+end\s+of\s+)?(?:20\d\d|next\s+\w+|\w+day|january|february|march|april|may|june|july|"
                r"august|september|october|november|december)\b", re.I), "has a deadline"),
    (re.compile(r"\d[\d.,]*\s*(?:k\b|m\b|%|eur\b|euros?|dollars?|usd|kg|kilos?|km|books?|countries|followers|clients|"
                r"customers|subscribers|pounds|lbs)", re.I), "has a number to hit"),
    (re.compile(r"[€$£]\s*\d", re.I), "has an amount of money"),
    (re.compile(r"^\s*(?:earn|lose|reach|achieve|get|become|finish|complete|launch|win|save|buy|publish|graduate|"
                r"pass|run a marathon|visit|build a)\b", re.I), "starts with a verb that ends when it is done"),
)


def _id(value, rule=None):
    v = value.get("id") or value.get("name") or "?"
    return "%s/%s" % (v, rule.get("id") or rule.get("action", "?")[:20]) if rule is not None else str(v)


def lint(compass):
    errors, warnings = [], []

    def err(code, where, msg):
        errors.append({"code": code, "where": where, "message": msg})

    def warn(code, where, msg):
        warnings.append({"code": code, "where": where, "message": msg})

    values = compass.get("values")
    if not isinstance(values, list) or not values:
        err("NO-VALUES", "compass", "the file has no `values` list")
        values = []

    seen_ids, seen_rule_ids = set(), set()
    if len(values) > 3:
        warn("TOO-MANY-VALUES", "compass", "%d values; start with at most 3 so each one gets real time (design choice)" % len(values))

    for value in values:
        if not isinstance(value, dict):
            err("VALUE-INVALID", "compass", "a value is not an object")
            continue
        vid = _id(value)
        if value.get("id") in seen_ids:
            err("VALUE-DUPLICATE-ID", vid, "two values share the id %r" % value.get("id"))
        seen_ids.add(value.get("id"))
        statement = (value.get("statement") or "").strip()
        if not statement:
            err("VALUE-NO-STATEMENT", vid, "write the value as a sentence in the person's words")
        else:
            for pattern, reason in GOAL_PATTERNS:
                if pattern.search(statement):
                    warn("VALUE-LOOKS-LIKE-GOAL", vid,
                         "this reads like a finishable goal (%s). Ask: could it ever be crossed off? If yes, move it to `goals`." % reason)
                    break
        rules = value.get("rules") or []
        if not rules:
            err("VALUE-NO-RULE", vid, "a value with no rule is a wish: add 1 to 3 rules that put it in the week")
        elif len(rules) > 3:
            warn("TOO-MANY-RULES", vid, "%d rules for one value; keep the 3 that matter (design choice)" % len(rules))

        for rule in rules:
            if not isinstance(rule, dict):
                err("RULE-INVALID", vid, "a rule is not an object")
                continue
            rid = _id(value, rule)
            if rule.get("id") in seen_rule_ids:
                err("RULE-DUPLICATE-ID", rid, "rule id %r is used twice" % rule.get("id"))
            seen_rule_ids.add(rule.get("id"))
            missing = [f for f in REQUIRED_RULE_FIELDS if rule.get(f) in (None, "")]
            if not rule.get("id"):
                missing.insert(0, "id")
            if missing:
                err("RULE-MISSING-FIELD", rid, "missing: %s" % ", ".join(missing))
            cadence = rule.get("cadence")
            if cadence not in (None, "") and sessions_per_week(cadence) is None:
                err("RULE-CADENCE-UNREADABLE", rid, "cadence %r not understood; use daily, weekdays, weekly, monthly or '3x/week'" % cadence)
            minutes = rule.get("minutes")
            if minutes not in (None, "") and (not isinstance(minutes, (int, float)) or isinstance(minutes, bool) or minutes <= 0):
                err("RULE-MINUTES-INVALID", rid, "`minutes` must be a positive number")
            cue = str(rule.get("cue") or "").strip().lower()
            if cue and any(v in cue for v in VAGUE_CUES):
                err("CUE-VAGUE", rid, "cue %r is not a time, place or event. Use something that happens anyway (\"after dinner, at the kitchen table\")." % rule.get("cue"))
            elif cue and len(cue) < 8:
                warn("CUE-SHORT", rid, "cue %r is very short; name the time and the place" % rule.get("cue"))
            swap = str(rule.get("swap") or "").strip().lower()
            if swap in EMPTY_SWAPS and swap != "":
                warn("SWAP-NOTHING", rid, "swap says %r. Time does not appear from nowhere: name what this replaces, or the slot that is really empty." % swap)
            mm, m = rule.get("minimum_minutes"), rule.get("minutes")
            if isinstance(mm, (int, float)) and isinstance(m, (int, float)) and not isinstance(mm, bool) and m > 0:
                if mm > m:
                    err("MINIMUM-ABOVE-NORMAL", rid, "minimum_minutes (%s) is larger than minutes (%s)" % (mm, m))
                elif mm > m / 2.0:
                    warn("MINIMUM-NOT-SMALL", rid, "the minimum dose (%s min) is more than half the normal one (%s min); a bad day needs a smaller floor" % (mm, m))

    # two rules fighting for the same slot
    cues = {}
    for value, rule in all_rules(compass):
        key = str(rule.get("cue") or "").strip().lower()
        if key:
            cues.setdefault(key, []).append(_id(value, rule))
    for key, owners in cues.items():
        if len(owners) > 1:
            warn("SAME-CUE", ", ".join(owners), "these rules share the cue %r; both cannot happen in one slot" % key)

    # time budget
    free = compass.get("week_hours_free")
    slack = compass.get("slack_share", 0.2)
    planned = 0.0
    unreadable = 0
    for _value, rule in all_rules(compass):
        mins = rule_minutes_per_week(rule)
        if mins is None:
            unreadable += 1
        else:
            planned += mins
    budget = {"planned_minutes": round(planned, 1), "free_minutes": None, "limit_minutes": None, "share": None, "unreadable_rules": unreadable}
    if not isinstance(free, (int, float)) or isinstance(free, bool) or free <= 0:
        err("BUDGET-UNKNOWN", "compass", "`week_hours_free` is missing or not positive: count the hours that are really free in a normal week first")
    elif not isinstance(slack, (int, float)) or isinstance(slack, bool) or not 0 <= slack < 0.9:
        err("SLACK-INVALID", "compass", "`slack_share` must be a number from 0 to 0.9")
    else:
        free_min = free * 60.0
        limit = free_min * (1 - slack)
        budget.update(free_minutes=free_min, limit_minutes=limit, share=round(planned / free_min, 3))
        if planned > limit:
            err("BUDGET-OVER", "compass", "rules need %s a week but only %s fit once %d%% slack is kept (free: %s). Cut a rule or lower a dose."
                % (fmt_hours(planned), fmt_hours(limit), round(slack * 100), fmt_hours(free_min)))
        elif slack < 0.1:
            warn("SLACK-LOW", "compass", "slack below 10%: one bad week will break the plan (rule of thumb, not a study)")

    # goals
    goals = compass.get("goals") or []
    value_ids = {v.get("id") for v in values if isinstance(v, dict)}
    if len(goals) > 3:
        warn("TOO-MANY-GOALS", "goals", "%d goals; more than 3 at once is a warning sign (design choice)" % len(goals))
    for goal in goals:
        if not isinstance(goal, dict):
            err("GOAL-INVALID", "goals", "a goal is not an object")
            continue
        gid = goal.get("id") or goal.get("outcome", "?")[:24]
        missing = [f for f in REQUIRED_GOAL_FIELDS if goal.get(f) in (None, "")]
        if missing:
            err("GOAL-MISSING-FIELD", str(gid), "missing: %s (a goal needs a specific outcome, a measure, feedback and a commitment)" % ", ".join(missing))
        if goal.get("value") and goal.get("value") not in value_ids:
            err("GOAL-UNKNOWN-VALUE", str(gid), "goal points to value %r, which does not exist" % goal.get("value"))
        if not goal.get("deadline"):
            warn("GOAL-NO-DEADLINE", str(gid), "no deadline: without one it is another value, or a wish")
    return errors, warnings, budget


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lint a sempolaris compass file.")
    ap.add_argument("compass")
    ap.add_argument("--json", action="store_true", help="print machine-readable output")
    args = ap.parse_args(argv)
    try:
        compass = load_compass(args.compass)
    except ValueError as exc:
        print("sempolaris lint: %s" % exc, file=sys.stderr)
        return 2
    errors, warnings, budget = lint(compass)
    if args.json:
        print(json.dumps({"errors": errors, "warnings": warnings, "budget": budget}, indent=2))
    else:
        print("sempolaris lint: %s" % args.compass)
        for item in errors:
            print("ERROR  %-24s %-14s %s" % (item["code"], item["where"], item["message"]))
        for item in warnings:
            print("WARN   %-24s %-14s %s" % (item["code"], item["where"], item["message"]))
        if budget["free_minutes"]:
            print("Budget: %s planned of %s free (%d%%); limit with slack %s"
                  % (fmt_hours(budget["planned_minutes"]), fmt_hours(budget["free_minutes"]), round(budget["share"] * 100), fmt_hours(budget["limit_minutes"])))
        print("Result: %d errors, %d warnings" % (len(errors), len(warnings)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
