# Rebate Tracker CLI

A local-first Python CLI for tracking mail-in rebates and cash-back offers — deadlines, submission status, and payouts with local JSON storage. No accounts, no keys, works offline.

## Usage

```bash
# Install
pip install -e .

# List all rebates
rebate-tracker list

# Add a new rebate
rebate-tracker add --product "Washing Machine" --rebate-amount 50 --purchase-date 2026-01-15 --submission-deadline 2026-03-15

# Check status
rebate-tracker status

# upcoming deadlines
rebate-tracker upcoming

# Remove a rebate
rebate-tracker remove 3
```