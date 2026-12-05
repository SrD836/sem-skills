#!/usr/bin/env python3
"""Run every script on known input and check the answers. Exit 0 if all pass.

Usage: python selftest.py
Standard library only. The expected numbers are worked out by hand in the comments.
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
fails = []


def run(script, *args, stdin=None):
    r = subprocess.run([PY, os.path.join(HERE, script)] + list(args), input=stdin, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout, r.stderr


def ok(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  " + detail))
    if not cond:
        fails.append(name)


# 1. rank_posts: 27/900 = 3.00, 14/700 = 2.00, 31/1800 = 1.72, 19/2400 = 0.79, 12/3300 = 0.36,
#    6/2000 = 0.30, 9/6000 = 0.15, 4/5100 = 0.08
posts = """title,views,bookmarks
Why I charge per project,"2,400",19
3 mistakes in logo briefs,900,27
Morning coffee,5100,4
My invoice template,1800,31
Make it pop,3300,12
Pricing page teardown,700,14
10 fonts,2000,6
A reply,6000,9
"""
code, out, err = run("rank_posts.py", "-", "--format", "json", "--min-views", "1000", stdin=posts)
rows = json.loads(out)
ok("rank order", [r["title"] for r in rows[:3]] == ["3 mistakes in logo briefs", "Pricing page teardown", "My invoice template"], str([r["title"] for r in rows[:3]]))
ok("rank values", [r["per_100"] for r in rows[:3]] == [3.0, 2.0, 1.72], str([r["per_100"] for r in rows[:3]]))
ok("rank last", rows[-1]["title"] == "Morning coffee" and rows[-1]["per_100"] == 0.08)
ok("rank low-views flag", rows[0]["low_views"] is True and rows[3]["low_views"] is False)
code, out, err = run("rank_posts.py", "-", stdin="a,100,200\n")
ok("rank rejects bookmarks > views", code == 2 and "exceed" in err)
code, out, err = run("rank_posts.py", "-", stdin="a,0,0\n")
ok("rank rejects zero views", code == 2)

# 2. claim_check on a pasted thread
thread = ("One report cancels 468 likes, so never post an opinion. Posting more than 4 times a day gets you a reach penalty. "
          "The best time to post is 8am. Reply within 30 minutes of anything big. Weights are fixed, so memorize them. "
          "Posts live forever in the feed. Share by copy link is worth 20 points. Posts die after 48 hours.")
code, out, err = run("claim_check.py", "--text", thread, "--format", "json")
res = {r["id"]: r["verdict"] for r in json.loads(out)["claims"]}
exp = {"report-cancels-likes": "contradicted", "posts-per-day-penalty": "not found", "best-time": "not found", "reply-30-min": "not found",
       "weights-fixed": "contradicted", "live-forever": "contradicted", "copy-link-20": "in the code", "48-hours": "in the code"}
ok("claim verdicts", all(res.get(k) == v for k, v in exp.items()), str({k: res.get(k) for k in exp}))
code, out, err = run("claim_check.py", "--text", "My cat always posts the best memes on Fridays.")
ok("claim unmatched is flagged", "No source" in out, out)
code, out, err = run("claim_check.py", "--list")
ok("claim list", code == 0 and "report-cancels-likes" in out)

# 3. week_plan: the sum is exact for several hours and weeks, and the kind of week is right
for h, w, kind in [(5, 1, "weekly"), (3, 1, "draft"), (3, 2, "pack"), (2, 1, "draft"), (2, 2, "pack"), (10, 1, "weekly")]:
    code, out, err = run("week_plan.py", "--hours", str(h), "--week", str(w), "--format", "json")
    p = json.loads(out)
    ok("week %sh w%s sum" % (h, w), code == 0 and p["sum"] == h * 60 and p["kind"] == kind, "sum=%s kind=%s" % (p["sum"], p["kind"]))
code, out, err = run("week_plan.py", "--hours", "0.2")
ok("week rejects tiny hours", code == 2)

# 4. draft_check
code, out, err = run("draft_check.py", "--kind", "quote", "--text", "True")
ok("quote True fails", code == 1 and "FAIL" in out, out)
code, out, err = run("draft_check.py", "--kind", "quote", "--text", "Only 3 of my 10 test posts got a reply within a day, so I would add a number before quoting this")
ok("quote with number passes", code == 0 and "PASS" in out, out)
code, out, err = run("draft_check.py", "--kind", "title", "--text", "How to double your bookmarks in 4 weeks")
ok("title template", code == 0 and "template" in out, out)
code, out, err = run("draft_check.py", "--kind", "title", "--text", "This guaranteed hack will make you viral overnight")
ok("title promise fails", code == 1 and "FAIL" in out, out)

# 5. test_review
with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "log.csv")
    open(p, "w", encoding="utf-8").write("week,shipped,passed_dm,quotes_added,reruns,pillar_done,minutes_used\n1,4,3,2,1,0,170\n2,3,2,3,1,1,185\n3,5,4,2,0,0,180\n4,4,3,4,1,1,175\n")
    code, out, err = run("test_review.py", p)
    # 16 shipped, 12 passed = 75 percent, 4 a week
    ok("review continues", code == 0 and "CONTINUE" in out and "75%" in out, out)
    open(p, "w", encoding="utf-8").write("week,shipped,passed_dm,quotes_added,reruns,pillar_done,minutes_used\n1,2,0,0,0,0,60\n2,1,0,0,0,0,40\n3,2,1,0,0,0,50\n4,2,0,0,0,0,50\n")
    code, out, err = run("test_review.py", p)
    ok("review stops", code == 0 and "STOP" in out, out)
    open(p, "w", encoding="utf-8").write("week,shipped,passed_dm,quotes_added,reruns,pillar_done,minutes_used\n1,4,3,2,1,0,170\n")
    code, out, err = run("test_review.py", p)
    ok("review waits for week 4", "KEEP GOING" in out, out)

print("\n%d failed" % len(fails) if fails else "\nall passed")
sys.exit(1 if fails else 0)
