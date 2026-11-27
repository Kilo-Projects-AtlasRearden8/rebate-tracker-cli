# STATUS: Rebate Tracker CLI

## What was built

A local-first Python CLI for shoppers tracking mail-in rebates and cash-back offers — deadlines, submission status, and payouts with local JSON storage.

Features:

- **Add rebates** with product name, rebate amount, purchase date, and submission deadline
- **List all rebates** with status and days-until-deadline information
- **Upcoming deadlines** — shows rebates with deadlines within 30 days, sorted by soonest
- **Status summary** — total rebates, total amount, paid vs pending dollar amounts
- **Mark rebates as submitted / paid** — records submission and payout dates
- **Remove rebates** no longer needed
- **Local JSON storage** — all data stored in `data/rebates.json`, no accounts or keys required
- **Date logic** — automatic deadline calculation, overdue detection, days-until-deadline tracking
- **CLI entry point** — `rebate-tracker` command plus `python -m rebate_tracker` support

## How to run it

```bash
# Install
pip install -e .

# Add a new rebate
rebate-tracker add --product "Washing Machine" --amount 50 --purchase-date 2026-01-15 --deadline 2026-03-15

# List all rebates
rebate-tracker list

# Check upcoming deadlines (within 30 days)
rebate-tracker upcoming

# Status summary
rebate-tracker status

# Mark a rebate as submitted
rebate-tracker submit 1

# Mark a rebate as paid
rebate-tracker pay 1

# Remove a rebate
rebate-tracker remove 1

# Run via module
python -m rebate_tracker --help
```

## Verification results

- All 10 unit tests pass (`python -m pytest tests/test_rebate.py -v`)
- CLI full workflow verified: add → list → submit → pay → status
- Date serialization/deserialization works correctly (ISO format to `datetime.date` and back)
- Local JSON storage persists data across runs
- `python -m rebate_tracker` module execution works
- MIT LICENSE file present with correct copyright: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README includes credit to Asdale Dynamics, LLC
- No `.github/workflows` files present
- No secrets, API keys, or personal data in any files

## Known gaps

- No persistent data backup beyond the local JSON file (by design — local-first)
- No cloud sync or cross-device support (by design — local-first)
- No API integration for retailer rebate lookups
- Calendar/reminder integration not included
- No graphical user interface — CLI only
- Cash-back offer tracking is basic (same data model as mail-in rebates)