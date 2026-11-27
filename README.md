# Rebate Tracker CLI

A friendly, local-first Python CLI for tracking mail-in rebates and cash-back offers. Keep on top of submission deadlines, submission status, and payouts — all stored locally on your computer. No accounts, no API keys, no data collection. Works offline.

---

**Copyright (c) 2026 Asdale Dynamics, LLC**

Brought to you by Asdale Dynamics, LLC (Indiana, formed Oct 2026). We make practical, beginner-friendly tools for everyday life. See the LICENSE file for full terms.

## What it does

Mail-in rebates can be easy to lose track of. You buy something, set the paperwork aside, and before you know it the submission deadline has passed — and your money is gone. This CLI helps you avoid that by:

- Tracking each rebate's submission deadline and alerting you when it's coming up
- Recording whether you've submitted or been paid for each rebate
- Showing a quick status summary of all your rebates at once
- Saving everything to a local JSON file on your computer — nothing goes to the cloud

## Install

```bash
pip install -e .
```

This installs the `rebate-tracker` command on your system.

## Usage

### Add a rebate

```bash
rebate-tracker add --product "Washing Machine" --amount 50 --purchase-date 2026-01-15 --deadline 2026-03-15
```

Options:
- `--product` — Name of the product (required)
- `--amount` — Rebate amount in dollars (default: 50.0)
- `--purchase-date` — Purchase date in YYYY-MM-DD format (required)
- `--deadline` — Submission deadline in YYYY-MM-DD format (required)

### List all rebates

```bash
rebate-tracker list
```

Shows every rebate with its product name, amount, and status. Pending rebates also show how many days are left until the deadline.

### Check upcoming deadlines

```bash
rebate-tracker upcoming
```

Lists rebates with deadlines within the next 30 days, sorted by soonest first.

### Status summary

```bash
rebate-tracker status
```

Shows a quick breakdown: total rebates, total dollar amount, how much has been paid out, and how much is still pending.

### Mark a rebate as submitted

```bash
rebate-tracker submit 1
```

Replace `1` with the rebate's ID number. Records today's date as the submission date.

### Mark a rebate as paid

```bash
rebate-tracker pay 1
```

Replace `1` with the rebate's ID number. Records today's date as the payout date.

### Remove a rebate

```bash
rebate-tracker remove 1
```

Replace `1` with the rebate's ID number. Deletes the rebate from your local records.

### Get help

```bash
rebate-tracker --help
rebate-tracker add --help
```

## Example workflow

Here's how you might use this in real life:

1. You buy a washing machine with a $50 mail-in rebate. The deadline is March 15, 2026.

   ```bash
   rebate-tracker add --product "Washing Machine" --amount 50 --purchase-date 2026-01-15 --deadline 2026-03-15
   ```

2. A few weeks later, you mail in the rebate form.

   ```bash
   rebate-tracker submit 1
   ```

3. A month later, the rebate check arrives.

   ```bash
   rebate-tracker pay 1
   ```

4. Want to see how much you've earned back this year?

   ```bash
   rebate-tracker status
   ```

## Design choices

- **Local-first**: Your rebate data lives in `data/rebates.json` on your computer. Nothing is sent anywhere.
- **No keys**: No API keys, no accounts, no sign-ups required.
- **Plain dates**: Dates use the familiar YYYY-MM-DD format.
- **Simple statuses**: Each rebate is pending, submitted, paid, or expired.

## Tests

Run the test suite with:

```bash
python -m pytest tests/test_rebate.py -v
```

All tests cover date logic, submission tracking, payment tracking, and removal.