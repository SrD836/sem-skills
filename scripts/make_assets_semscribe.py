#!/usr/bin/env python3
"""Builds the semscribe card (assets/skills/semscribe.svg) and cover (assets/covers/semscribe.svg).
Reuses the helpers of make_assets.py without running its file-writing part (that would overwrite the shared artwork).
Run: python scripts/make_assets_semscribe.py. Edit RESULTS when the test numbers change."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, "make_assets.py"), encoding="utf-8").read().split('write(OUT + "/logo.svg"')[0]
ns = {"__file__": os.path.join(HERE, "make_assets.py"), "__name__": "make_assets"}
exec(compile(SRC, "make_assets.py", "exec"), ns)

OUT = ns["OUT"]
BG, PANEL, EDGE, TEXT, MUTED, TRACK = ns["BG"], ns["PANEL"], ns["EDGE"], ns["TEXT"], ns["MUTED"], ns["TRACK"]
GREEN, AMBER, BLUE, VIOLET, GREY = ns["GREEN"], ns["AMBER"], ns["BLUE"], ns["VIOLET"], ns["GREY"]
head, titlebar, mono, runs, pixel_text, logo_s, ADV = (ns[k] for k in ("head", "titlebar", "mono", "runs", "pixel_text", "logo_s", "ADV"))

# checks passed out of 42 (14 checks x 3 scenarios), blind graded, round 1 after the command rename (see evals/semscribe/round-1/grades.md)
RESULTS = [("Haiku", 18, 24), ("Sonnet", 17, 31)]
MAXC = 42

NAME = "semscribe"
CARD = dict(kind="Technical", col=BLUE, post="007", slug="007-dangerously-good-ai-agents", ptitle="Can a Folder of Text Make You Better at AI?",
            desc="Turns one repeated job into a brief, a short memory and a one-page skill, then tests it with noise-aware scores.",
            steps="job › brief › memory › skill › test › decide with the noise",
            max=MAXC, rows=RESULTS, note="Round 1 after the command rename, graded blind")


def make_cover():
    W, H = 1280, 640
    svg = head(W, H, "semscribe",
               "A dark terminal window with the Semanalia pixel S logo, the name semscribe, the line Decide what to keep up, and what to let rot, "
               "a small chart of checks passed without and with the skill (Haiku 18 to 24 of 42, Sonnet 17 to 31 of 42) and the command /plugin install semscribe@sem-skills.",
               blink=True)
    svg += '<defs><radialGradient id="g" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="%s" stop-opacity=".16"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient></defs>' % (BLUE, BLUE)
    svg += '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG)
    svg += titlebar(40, 40, 1200, 560, "~/sem-skills/plugins/semscribe", size=18, r=14, bar=48)
    svg += '<circle cx="210" cy="340" r="230" fill="url(#g)"/>'
    svg += logo_s(100, 230, 220)
    X = 390
    svg += runs(X, 150, 24, [("~/sem-skills/plugins", BLUE), (" $ ", MUTED), ("ls semscribe", GREEN)])
    svg += pixel_text(X, 176, NAME, 12, TEXT)
    svg += '<rect x="%d" y="286" width="228" height="8" fill="%s"/>' % (X, AMBER)
    svg += mono(X, 342, 28, "Write it down. Then test it.", GREEN, bold=True)
    svg += mono(X, 372, 18, "post 007 · Can a Folder of Text Make You Better at AI?", MUTED)
    # mini chart
    svg += runs(X, 414, 16, [("$ ", GREEN), ("evals --checks-passed", BLUE), ("  of 42, blind", MUTED)])
    TX, TW, BH = 500, 420, 22
    unit = TW / MAXC
    for i, (m, a, b) in enumerate(RESULTS):
        y = 430 + i * 36
        svg += mono(X, y + 17, 18, m, TEXT)
        svg += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (TX, y, TW, BH, TRACK)
        svg += '<rect x="%d" y="%d" width="%g" height="%d" fill="%s"/>' % (TX, y, a * unit, BH, GREY)
        svg += '<rect x="%g" y="%d" width="%g" height="%d" fill="%s"/>' % (TX + a * unit, y, (b - a) * unit, BH, BLUE)
        val = "%d → %d" % (a, b)
        svg += mono(TX + TW + 20, y + 17, 18, val, TEXT)
        svg += mono(TX + TW + 20 + (len(val) + 1) * 18 * ADV, y + 17, 18, "+%d" % (b - a), AMBER, bold=True)
    svg += '<rect x="%d" y="520" width="790" height="56" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (X, BG, EDGE)
    svg += runs(X + 24, 556, 24, [("$ ", GREEN), ("/plugin install ", TEXT), ("semscribe@sem-skills", BLUE)])
    cx = X + 24 + len("$ /plugin install semscribe@sem-skills") * 24 * ADV + 10
    svg += '<rect class="c" x="%g" y="534" width="14" height="28" fill="%s"/>' % (cx, AMBER)
    svg += "</svg>"
    return svg


def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(s + "\n")


write(os.path.join(OUT, "skills", NAME + ".svg"), ns["make_card"](NAME, CARD))
write(os.path.join(OUT, "covers", NAME + ".svg"), make_cover())
print("ok")
