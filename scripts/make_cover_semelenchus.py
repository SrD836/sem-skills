#!/usr/bin/env python3
"""Builds the semelenchus skill card (720x440) and GitHub cover (1280x640) with the helpers of make_assets.py.
Run from anywhere: python scripts/make_cover_semelenchus.py. Edit RESULTS when the test results change."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_assets as M  # noqa: E402

NAME = "semelenchus"
MAXC = 42  # 3 scenarios x 14 checks
RESULTS = [("Haiku", 0, 33), ("Sonnet", 2, 40)]  # round 1, graded blind: without skill -> with skill

CARD = dict(kind="Technical", col=M.BLUE, post="011", slug="011-learn-fast-get-corrected",
            ptitle="Do You Learn at the Speed You Get Corrected?",
            desc="Plans learning by corrections: a tutor, a separate examiner, a ledger and review dates from your deadline.",
            steps="diagnose › one judge › core list › try first › recall › returns",
            max=MAXC, rows=RESULTS, note="Round 1, 1 run per case, 3 cases, graded blind")


def cover():
    W, H = 1280, 640
    svg = M.head(W, H, "semelenchus", "A dark terminal window with the Semanalia pixel S logo, the pixel title semelenchus, the line Learn at the speed you get corrected, the three agents tutor, examiner and reviewer, the test result and the install command /plugin install semelenchus@sem-skills.", blink=True)
    svg += '<defs><radialGradient id="g" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="%s" stop-opacity=".16"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient></defs>' % (M.BLUE, M.BLUE)
    svg += '<rect width="%d" height="%d" fill="%s"/>' % (W, H, M.BG)
    svg += M.titlebar(40, 40, 1200, 560, "~/sem-skills/plugins/semelenchus", size=18, r=14, bar=48)
    svg += '<circle cx="210" cy="360" r="230" fill="url(#g)"/>'
    svg += M.logo_s(100, 250, 220)
    X = 390
    svg += M.runs(X, 170, 24, [("~/sem-skills", M.BLUE), (" $ ", M.MUTED), ("cat", M.GREEN), (" skills/semelenchus", M.TEXT)])
    svg += M.pixel_text(X, 196, NAME, 11, M.BLUE)
    svg += '<rect x="%d" y="318" width="228" height="8" fill="%s"/>' % (X, M.AMBER)
    svg += M.mono(X, 382, 34, "Learn at the speed you get corrected.", M.GREEN, bold=True)
    # three agents
    x = X
    for i, (n, col) in enumerate([("tutor", M.BLUE), ("examiner", M.AMBER), ("reviewer", M.GREEN)]):
        if i:
            svg += M.mono(x, 438, 24, "›", M.MUTED)
            x += 4 * 24 * M.ADV
        svg += M.mono(x, 438, 24, n, col)
        x += len(n) * 24 * M.ADV + 3 * 24 * M.ADV
    svg += M.mono(X, 472, 16, "a teacher, an examiner who never sees the lesson, and an auditor of the plan", M.MUTED)
    # results strip
    parts = [("checks passed of %d  " % MAXC, M.MUTED)]
    for m, a, b in RESULTS:
        parts += [("%s " % m, M.TEXT), ("%d" % a, M.GREY), (" → ", M.AMBER), ("%d" % b, M.GREEN), ("   ", M.TEXT)]
    svg += M.runs(X, 506, 20, parts)
    # install line
    svg += '<rect x="%d" y="524" width="790" height="56" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (X, M.BG, M.EDGE)
    svg += M.runs(X + 28, 560, 26, [("$ ", M.GREEN), ("/plugin install ", M.TEXT), ("semelenchus@sem-skills", M.BLUE)])
    cx = X + 28 + len("$ /plugin install semelenchus@sem-skills") * 26 * M.ADV + 10
    svg += '<rect class="c" x="%g" y="538" width="14" height="28" fill="%s"/>' % (cx, M.AMBER)
    svg += "</svg>"
    return svg


def main():
    root = os.path.dirname(M.OUT)
    os.makedirs(os.path.join(M.OUT, "covers"), exist_ok=True)
    M.write(os.path.join(M.OUT, "skills", NAME + ".svg"), M.make_card(NAME, CARD))
    M.write(os.path.join(M.OUT, "covers", NAME + ".svg"), cover())
    print("wrote assets/skills/%s.svg and assets/covers/%s.svg under %s" % (NAME, NAME, root))


if __name__ == "__main__":
    main()
