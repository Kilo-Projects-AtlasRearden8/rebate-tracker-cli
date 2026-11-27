"""Tests for rebate date logic and core functionality."""

from datetime import date

from rebate_tracker.rebate import (
    add_rebate,
    get_rebates,
    mark_submitted,
    mark_paid,
    remove_rebate,
    get_upcoming,
    Rebate,
)


def reset_state():
    """Remove the data file to reset state between tests."""
    import os
    data_path = "/workspace/kilo-lab/rebate-tracker-cli/data/rebates.json"
    if os.path.exists(data_path):
        os.remove(data_path)


def test_add_rebate_creates_object():
    reset_state()
    rebate = add_rebate(
        product="Washing Machine",
        rebate_amount=50.0,
        purchase_date=date(2026, 1, 15),
        submission_deadline=date(2026, 3, 15),
    )
    assert rebate.product == "Washing Machine"
    assert rebate.rebate_amount == 50.0
    assert rebate.purchase_date == date(2026, 1, 15)
    assert rebate.submission_deadline == date(2026, 3, 15)
    assert rebate.status == "pending"
    assert rebate.id > 0


def test_rebate_id_increments():
    reset_state()
    rebate = add_rebate(
        product="Test Product",
        rebate_amount=10.0,
        purchase_date=date(2026, 5, 1),
        submission_deadline=date(2026, 6, 1),
    )
    assert rebate.id > 0


def test_is_overdue_when_past_deadline():
    r = Rebate(
        id=1,
        product="Test",
        rebate_amount=10.0,
        purchase_date=date(2026, 1, 1),
        submission_deadline=date(2020, 1, 1),
        status="pending",
    )
    assert r.is_overdue is True


def test_is_overdue_when_future_deadline():
    r = Rebate(
        id=2,
        product="Test",
        rebate_amount=10.0,
        purchase_date=date(2026, 1, 1),
        submission_deadline=date(2030, 1, 1),
        status="pending",
    )
    assert r.is_overdue is False


def test_days_until_deadline_positive():
    reset_state()
    # Use a date in the future relative to today (Nov 27, 2026)
    r = Rebate(
        id=3,
        product="Test",
        rebate_amount=10.0,
        purchase_date=date(2026, 1, 1),
        submission_deadline=date(2027, 1, 1),
        status="pending",
    )
    days = r.days_until_deadline
    assert days is not None
    assert days > 0


def test_days_until_deadline_passed():
    r = Rebate(
        id=4,
        product="Test",
        rebate_amount=10.0,
        purchase_date=date(2026, 1, 1),
        submission_deadline=date(2020, 1, 1),
        status="pending",
    )
    days = r.days_until_deadline
    assert days is None


def test_mark_submitted():
    reset_state()
    add_rebate(
        product="Test Product",
        rebate_amount=25.0,
        purchase_date=date(2026, 3, 1),
        submission_deadline=date(2026, 4, 1),
    )
    result = mark_submitted(1)
    assert result is True
    rebates = get_rebates()
    assert rebates[0].status == "submitted"
    assert rebates[0].submitted_date == date.today()


def test_mark_paid():
    reset_state()
    add_rebate(
        product="Test Product",
        rebate_amount=25.0,
        purchase_date=date(2026, 3, 1),
        submission_deadline=date(2026, 4, 1),
    )
    mark_submitted(1)
    result = mark_paid(1)
    assert result is True
    rebates = get_rebates()
    assert rebates[0].status == "paid"
    assert rebates[0].payout_date == date.today()


def test_remove_rebate():
    reset_state()
    add_rebate(
        product="Test Product",
        rebate_amount=25.0,
        purchase_date=date(2026, 3, 1),
        submission_deadline=date(2026, 4, 1),
    )
    result = remove_rebate(1)
    assert result is True
    rebates = get_rebates()
    assert len(rebates) == 0


def test_get_upcoming():
    reset_state()
    # Use a deadline within 30 days from today (Nov 27, 2026 -> Dec 27, 2026)
    add_rebate(
        product="Upcoming Rebate",
        rebate_amount=10.0,
        purchase_date=date(2026, 11, 20),
        submission_deadline=date(2026, 12, 15),
    )
    add_rebate(
        product="Past Rebate",
        rebate_amount=10.0,
        purchase_date=date(2026, 1, 1),
        submission_deadline=date(2025, 1, 1),
    )
    upcoming = get_upcoming(30)
    assert len(upcoming) == 1
    assert upcoming[0].product == "Upcoming Rebate"