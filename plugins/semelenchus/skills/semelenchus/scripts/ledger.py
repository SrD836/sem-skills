#!/usr/bin/env python3
"""A plain CSV ledger of attempts and corrections. Standard library only.

File columns: date,item,kind,result,confidence,fix
  kind        recall (cold, no notes) | use (real situation) | explain (out loud or on paper) | attempt (first try before studying)
  result      ok | partial | wrong
  confidence  0-100, what you expected to score before you tried (optional)
  fix         what the correction was, in your words (needed for partial and wrong)

Commands:
  python ledger.py add --file ledger.csv --item "ordering a coffee" --kind use --result wrong --fix "past tense of querer" [--conf 70] [--date 2026-12-05]
  python ledger.py stats --file ledger.csv [--target 12]
  python ledger.py due --file ledger.csv --gap 5 [--today 2026-12-10]
  python ledger.py init --file ledger.csv
"""
import argparse
import csv
import os
import sys
from collections import OrderedDict, defaultdict
from datetime import date, timedelta

COLS = ["date", "item", "kind", "result", "confidence", "fix"]
KINDS = {"recall", "use", "explain", "attempt"}
RESULTS = {"ok", "partial", "wrong"}


def read(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        for c in COLS:
            r.setdefault(c, "")
    return rows


def write_header(path):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerow(COLS)


def parse_day(s):
    return date.fromisoformat(s)


def cmd_init(a):
    if os.path.exists(a.file):
        sys.exit("%s already exists" % a.file)
    write_header(a.file)
    print("created " + a.file)


def cmd_add(a):
    if a.kind not in KINDS:
        sys.exit("kind must be one of: " + ", ".join(sorted(KINDS)))
    if a.result not in RESULTS:
        sys.exit("result must be one of: " + ", ".join(sorted(RESULTS)))
    if a.result != "ok" and not (a.fix or "").strip():
        sys.exit("a partial or wrong result needs --fix: say what the correction was")
    if a.conf is not None and not 0 <= a.conf <= 100:
        sys.exit("--conf must be between 0 and 100")
    day = a.date or date.today().isoformat()
    parse_day(day)
    if not os.path.exists(a.file):
        write_header(a.file)
    with open(a.file, "a", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerow([day, a.item, a.kind, a.result, "" if a.conf is None else a.conf, a.fix or ""])
    print("added: %s | %s | %s" % (day, a.kind, a.result))


def week_key(d):
    iso = d.isocalendar()
    return "%d-W%02d" % (iso[0], iso[1])


def cmd_stats(a):
    rows = read(a.file)
    if not rows:
        sys.exit("no rows in " + a.file)
    weeks = OrderedDict()
    for r in sorted(rows, key=lambda r: r["date"]):
        weeks.setdefault(week_key(parse_day(r["date"])), []).append(r)
    print("week      attempts corrections cold-recall use-tries flags")
    for wk, rs in weeks.items():
        attempts = len(rs)
        corr = [r for r in rs if r["result"] in ("partial", "wrong") and r["fix"].strip()]
        rec = [r for r in rs if r["kind"] == "recall"]
        rec_ok = sum(1 for r in rec if r["result"] == "ok")
        use = [r for r in rs if r["kind"] == "use"]
        flags = []
        if len(corr) < a.target:
            flags.append("%d corrections is under the %d a week rule of thumb: mostly watching?" % (len(corr), a.target))
        if not use:
            flags.append("no real-situation attempt")
        if any(r["result"] != "ok" and not r["fix"].strip() for r in rs):
            flags.append("misses logged without a fix")
        pct = ("%d%%" % round(100.0 * rec_ok / len(rec))) if rec else "n/a"
        print("%-9s %8d %11d %10s %9d %s" % (wk, attempts, len(corr), pct, len(use), "; ".join(flags) or "-"))
    # repeated misses: the same item wrong in two or more different weeks
    by_item = defaultdict(set)
    for r in rows:
        if r["result"] == "wrong":
            by_item[r["item"].strip().lower()].add(week_key(parse_day(r["date"])))
    stuck = sorted(i for i, w in by_item.items() if len(w) >= 2)
    if stuck:
        print("\nWrong in two or more different weeks (change how you practise these): " + "; ".join(stuck))
    print("\nA rising correction count is not proof of learning. Read it next to the cold-recall rate.")


def cmd_due(a):
    rows = read(a.file)
    if not rows:
        sys.exit("no rows in " + a.file)
    today = parse_day(a.today) if a.today else date.today()
    last = {}
    for r in sorted(rows, key=lambda r: r["date"]):
        if r["kind"] in ("recall", "explain", "use"):
            last[r["item"].strip()] = r
    due = []
    for item, r in last.items():
        d = parse_day(r["date"])
        wait = 1 if r["result"] != "ok" else a.gap
        if (today - d).days >= wait:
            due.append((d, item, r["result"]))
    if not due:
        print("nothing due on %s" % today.isoformat())
        return
    print("due on %s (misses come back after 1 day, hits after %d):" % (today.isoformat(), a.gap))
    for d, item, res in sorted(due):
        print("  %s  last %s (%s)" % (item, d.isoformat(), res))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init"); p.add_argument("--file", required=True); p.set_defaults(fn=cmd_init)
    p = sub.add_parser("add"); p.add_argument("--file", required=True)
    p.add_argument("--item", required=True); p.add_argument("--kind", required=True); p.add_argument("--result", required=True)
    p.add_argument("--fix", default=""); p.add_argument("--conf", type=int); p.add_argument("--date"); p.set_defaults(fn=cmd_add)
    p = sub.add_parser("stats"); p.add_argument("--file", required=True); p.add_argument("--target", type=int, default=12); p.set_defaults(fn=cmd_stats)
    p = sub.add_parser("due"); p.add_argument("--file", required=True); p.add_argument("--gap", type=int, default=3); p.add_argument("--today"); p.set_defaults(fn=cmd_due)
    a = ap.parse_args(argv)
    a.fn(a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
