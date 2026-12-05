#!/usr/bin/env python3
"""Self-test for the semelenchus scripts. Standard library only.

  python selftest.py        # prints OK and exits 0, or lists the failures and exits 1
"""
import os
import subprocess
import sys
import tempfile
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
fails = []


def run(script, *args):
    r = subprocess.run([sys.executable, os.path.join(HERE, script)] + list(args), capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout, r.stderr


def check(name, cond, detail=""):
    if not cond:
        fails.append("%s %s" % (name, detail))


# schedule.py
sys.path.insert(0, HERE)
import review_schedule as S  # noqa: E402
import calibrate as C  # noqa: E402
import diagnose as D  # noqa: E402

check("gap 7 days", S.gaps(7) == {"low": 1, "mid": 2, "high": 3}, str(S.gaps(7)))
check("gap 21 days", S.gaps(21) == {"low": 3, "mid": 5, "high": 7}, str(S.gaps(21)))
check("gap 365 days", S.gaps(365)["mid"] == 27, str(S.gaps(365)))
check("share is continuous at 7", abs(S.share(7, "mid") - 0.30) < 1e-9)
check("share is continuous at 365", abs(S.share(365, "mid") - 0.075) < 1e-9)
p = S.plan(21, date(2026, 12, 5))
check("plan offsets", p["review_day_offsets"] == [5, 10, 15, 20], str(p["review_day_offsets"]))
check("plan dates", p["review_dates"] == ["2026-12-10", "2026-12-15", "2026-12-20", "2026-12-25"], str(p.get("review_dates")))
check("needed_on", p["needed_on"] == "2026-12-26")
check("post default", S.post_default(21)["offsets"] == [1, 3, 7])
check("post default short", S.post_default(5)["offsets"] == [1, 3])
rc, out, err = run("review_schedule.py", "--start", "2026-12-05", "--test", "2026-12-26")
check("schedule cli", rc == 0 and "Gap between reviews: 5 days (range 3 to 7)" in out, out + err)
rc, out, err = run("review_schedule.py", "--days", "1")
check("schedule rejects 1 day", rc != 0)
rc, out, err = run("review_schedule.py", "--start", "2026-13-01", "--test", "2026-12-26")
check("schedule rejects bad date", rc != 0)

# diagnose.py
d = D.diagnose(60, 12, 6, 4)
check("diagnose per week", d["corrections_per_week"] == 0.3 and d["hours_per_week"] == 5.0, str(d))
check("diagnose reading", "input" in d["reading"])
check("diagnose zero", "No corrections" in D.diagnose(10, 2, 3, 0)["reading"])
try:
    D.diagnose(10, 2, 1, 5)
    check("diagnose rejects corrections > attempts", False)
except ValueError:
    pass

# calibrate.py
rows = [{"item": "a", "confidence": "90", "result": "wrong"}, {"item": "b", "confidence": "80", "result": "ok"},
        {"item": "c", "confidence": "", "result": "ok"}, {"item": "d", "confidence": "50", "result": "partial"}]
r = C.analyse(rows)
check("calibrate n", r["n"] == 3, str(r))
check("calibrate gap", r["gap"] == round((90 + 80 + 50) / 3 - 100 * (0 + 1 + 0.5) / 3, 1), str(r))
check("calibrate sure and wrong", r["sure_and_wrong"] == [("a", 90.0)], str(r["sure_and_wrong"]))

# ledger.py end to end
with tempfile.TemporaryDirectory() as tmp:
    f = os.path.join(tmp, "l.csv")
    rc, out, err = run("ledger.py", "add", "--file", f, "--item", "coffee order", "--kind", "use", "--result", "wrong", "--fix", "past tense", "--conf", "70", "--date", "2026-12-07")
    check("ledger add", rc == 0, err)
    rc, out, err = run("ledger.py", "add", "--file", f, "--item", "coffee order", "--kind", "use", "--result", "wrong", "--date", "2026-12-08")
    check("ledger needs fix", rc != 0)
    rc, out, err = run("ledger.py", "add", "--file", f, "--item", "numbers 1-20", "--kind", "recall", "--result", "ok", "--conf", "60", "--date", "2026-12-07")
    check("ledger add recall", rc == 0, err)
    rc, out, err = run("ledger.py", "add", "--file", f, "--item", "coffee order", "--kind", "use", "--result", "wrong", "--fix", "article", "--date", "2026-12-15")
    check("ledger add week 2", rc == 0, err)
    rc, out, err = run("ledger.py", "add", "--file", f, "--item", "x", "--kind", "watch", "--result", "ok")
    check("ledger rejects kind", rc != 0)
    rc, out, err = run("ledger.py", "stats", "--file", f)
    check("ledger stats", rc == 0 and "2026-W50" in out and "2026-W51" in out and "coffee order" in out, out + err)
    check("ledger stats flags", "mostly watching" in out, out)
    rc, out, err = run("ledger.py", "due", "--file", f, "--gap", "3", "--today", "2026-12-16")
    check("ledger due", rc == 0 and "numbers 1-20" in out and "coffee order" in out, out + err)
    rc, out, err = run("ledger.py", "due", "--file", f, "--gap", "3", "--today", "2026-12-07")
    check("ledger due empty", "nothing due" in out, out)
    rc, out, err = run("calibrate.py", f)
    check("calibrate cli", rc == 0 and "rated attempts: 2" in out, out + err)

if fails:
    print("FAIL")
    for x in fails:
        print(" - " + x)
    sys.exit(1)
print("OK")
