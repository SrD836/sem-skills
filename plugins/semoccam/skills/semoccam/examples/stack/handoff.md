# Handoff: invoice rounding fix

## Goal
Make invoice totals round half up to 2 decimals in every currency, without touching the legacy exporter.

## Verified decisions
- Rounding lives in `src/billing/taxes.py`, not in the schema (verified: `make test-local` passes 41 of 41, commit 3fa91c2).
- The JPY case needs 0 decimals (verified: tests/test_taxes.py:88 fails without it).

## Files
- `src/billing/taxes.py`: new `round_money()` added, not yet used by `src/billing/invoices.py`.
- `src/billing/invoices.py`: still calls the old rounding at line 57.
- `tests/test_taxes.py`: 6 new cases.

## Open questions (not verified)
- Whether the exporter reads the rounded value or recomputes it.

## Next step
Replace the call at `src/billing/invoices.py:57` with `round_money()` and run `make test-local`.
