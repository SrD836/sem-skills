# A finished session (invented example)

An invented founder, with invented numbers, deciding whether to move to annual pricing. It shows what each file looks like after a
session: `dump.md` is the messy first draft before it was frozen, and `ws/` is the workspace: `brief.md`, the frozen `v0-mess.md`, the
claim ledger `ledger.json` (13 claims: 2 hold, 3 changed, 4 dropped, 4 open), one tidy pass `v1-tidy.md`, `junk.md`, and `receipt.md`.
The calculations are real: 0.959^12 = 0.605, so 39.5% leave within a year; 29 x 12 x 0.8 = 278.40; expected first-year payments of a monthly
customer 29 x 9.63 = 279.32.

Check it yourself from the `scripts/` folder:

    python claims.py check ../examples/pricing-session/ws/ledger.json
    python receipt_check.py ../examples/pricing-session/ws/receipt.md --meta ../examples/pricing-session/ws/meta.json --draft ../examples/pricing-session/ws/v1-tidy.md
    python workspace.py status ../examples/pricing-session/ws
