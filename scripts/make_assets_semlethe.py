#!/usr/bin/env python3
"""Builds the semlethe artwork: the skill card (assets/skills/semlethe.svg) and the GitHub cover (assets/covers/semlethe.svg).
Reuses the drawing helpers of make_assets.py (the part before its TARJETAS section) without running its writers,
so it never touches the other skills' artwork. Run from anywhere: python scripts/make_assets_semlethe.py.
Edit RESULTS when the eval numbers change."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "assets")
src = open(os.path.join(HERE, "make_assets.py"), encoding="utf-8").read()
helpers = src.split("# ====================================================================== LOGO")[0]
ns = {"__file__": os.path.join(HERE, "make_assets.py")}
exec(compile(helpers, "make_assets_helpers", "exec"), ns)  # defines colours, mono, runs, pixel_text, titlebar, logo_s, head
g = ns
wrap_src = src[src.index("def wrap(s, n):"):src.index("def make_card(")]
exec(compile(wrap_src, "wrap", "exec"), ns)

BG, EDGE, TEXT, MUTED, TRACK = g["BG"], g["EDGE"], g["TEXT"], g["MUTED"], g["TRACK"]
GREEN, AMBER, BLUE, VIOLET, GREY, ADV = g["GREEN"], g["AMBER"], g["BLUE"], g["VIOLET"], g["GREY"], g["ADV"]
mono, runs, pixel_text, titlebar, logo_s, head = g["mono"], g["runs"], g["pixel_text"], g["titlebar"], g["logo_s"], g["head"]
wrap = ns["wrap"]

NAME = "semlethe"
COL = BLUE
# Totals over 3 scenarios x 14 checks = 42. (baseline, with skill) per model, from evals/semlethe/round-N/grades.md
RESULTS = {"Haiku": (25, 35), "Sonnet": (27, 40)}
MAXC = 42


def make_card():
    W, H = 720, 440
    r2 = RESULTS
    desc = "Audits an agent's memory against its transcripts and plans a dreaming pass into a new store."
    svg = head(W, H, "semlethe skill card",
               "semlethe, a technical skill from Semanalia post 016. %s Checks passed out of %d, without the skill and with it: %s." % (
                   desc, MAXC, "; ".join("%s %d and %d" % (m, a, b) for m, (a, b) in r2.items())))
    svg += '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG)
    svg += titlebar(12, 12, 696, 416, "~/sem-skills/plugins/" + NAME, size=15, bar=36)
    svg += pixel_text(40, 70, NAME, 6, COL)
    kind = "Technical"
    tw = len(kind) * ADV * 18 + 28
    svg += '<rect x="%g" y="80" width="%g" height="30" rx="5" fill="none" stroke="%s" stroke-width="2"/>' % (680 - tw, tw, COL)
    svg += mono(680 - tw / 2, 101, 18, kind, COL, anchor="middle")
    svg += '<rect x="40" y="134" width="100" height="4" fill="%s"/>' % AMBER
    lines = wrap(desc, 58)
    assert len(lines) <= 2
    for i, line in enumerate(lines):
        svg += mono(40, 170 + i * 25, 18, line, TEXT)
    steps = "audit › evidence › dream plan › review › test"
    parts = []
    for i, s in enumerate(steps.split(" › ")):
        if i:
            parts.append((" › ", AMBER))
        parts.append((s, MUTED))
    svg += runs(40, 226, 16, parts)
    svg += '<rect x="32" y="244" width="656" height="140" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (BG, EDGE)
    svg += runs(52, 270, 16, [("$ ", GREEN), ("evals --checks-passed", BLUE)])
    TX, TW, BH = 130, 380, 11
    unit = TW / MAXC
    for i, (m, (a, b)) in enumerate(r2.items()):
        y = 284 + i * 40
        svg += mono(52, y + 20, 18, m, TEXT)
        svg += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (TX, y, TW, BH, TRACK)
        svg += '<rect x="%d" y="%d" width="%g" height="%d" fill="%s"/>' % (TX, y, a * unit, BH, GREY)
        svg += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (TX, y + BH + 2, TW, BH, TRACK)
        svg += '<rect x="%d" y="%d" width="%g" height="%d" fill="%s"/>' % (TX, y + BH + 2, b * unit, BH, COL)
        val = "%d vs %d" % (a, b)
        svg += mono(530, y + 20, 18, val, TEXT)
        d = b - a
        svg += mono(530 + (len(val) + 1) * 18 * ADV, y + 20, 18, ("+%d" % d) if d >= 0 else ("%d" % d), AMBER, bold=True)
    svg += mono(52, 374, 14, "1 run per case, 3 cases, graded blind", MUTED)
    svg += mono(668, 374, 14, "max %d" % MAXC, MUTED, anchor="end")
    svg += runs(40, 412, 16, [("└ ", AMBER), ("post 016", BLUE), (" · Claude's agents dream to remember better", TEXT)])
    svg += "</svg>"
    return svg


def make_cover():
    W, H = 1280, 640
    svg = head(W, H, "semlethe", "A dark terminal window with the Semanalia pixel S logo, the pixel word semlethe, the line What an agent keeps, and what it lets go, the four parts audit, evidence, dream and review, and the install command /plugin install semlethe@sem-skills.", blink=True)
    svg += '<defs><radialGradient id="g" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="%s" stop-opacity=".16"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient></defs>' % (GREEN, GREEN)
    svg += '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG)
    svg += titlebar(40, 40, 1200, 560, "~/sem-skills/semlethe", size=18, r=14, bar=48)
    svg += '<circle cx="210" cy="360" r="230" fill="url(#g)"/>'
    svg += logo_s(100, 250, 220)
    X = 390
    svg += runs(X, 170, 24, [("~/memory", BLUE), (" $ ", MUTED), ("semlethe audit .", GREEN)])
    svg += pixel_text(X, 196, NAME, 12, TEXT)
    svg += '<rect x="%d" y="318" width="228" height="8" fill="%s"/>' % (X, AMBER)
    svg += mono(X, 382, 30, "What an agent keeps, and what it lets go.", GREEN, bold=True)
    cw = 22 * ADV
    x = X
    for n, col in (("audit", BLUE), ("evidence", BLUE), ("dream", VIOLET), ("review", VIOLET)):
        svg += mono(x, 438, 22, n, col)
        x += len(n) * cw + 3 * cw
    svg += mono(X, 478, 16, "scripts, a dreamer and a reviewer subagent, 15 passing tests", MUTED)
    svg += '<rect x="%d" y="506" width="790" height="64" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (X, BG, EDGE)
    svg += runs(X + 28, 547, 28, [("$ ", GREEN), ("/plugin install ", TEXT), ("semlethe@sem-skills", BLUE)])
    cx = X + 28 + len("$ /plugin install semlethe@sem-skills") * 28 * ADV + 10
    svg += '<rect class="c" x="%g" y="522" width="16" height="32" fill="%s"/>' % (cx, AMBER)
    svg += "</svg>"
    return svg


def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(s + "\n")


write(os.path.join(OUT, "skills", NAME + ".svg"), make_card())
write(os.path.join(OUT, "covers", NAME + ".svg"), make_cover())
print("ok")
