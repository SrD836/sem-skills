# acme-billing

Invoicing service. Python 3.12, FastAPI.

## Layout
src/
├── api/
│   ├── routes.py
│   └── schemas.py
├── billing/
│   ├── invoices.py
│   └── taxes.py
└── db/
    └── models.py
tests/
├── test_invoices.py
└── test_taxes.py

## Gotchas
- Tests run with `make test-local`, not `pytest`: the CI wrapper sets the tax table.
- All shared types live in `src/db/models.py` and nowhere else.
