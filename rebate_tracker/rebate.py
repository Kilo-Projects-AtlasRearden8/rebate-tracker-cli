"""Core rebate logic: deadlines, status, and payout tracking."""

from dataclasses import dataclass, field, asdict
from datetime import date
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
DATA_FILE = DATA_DIR / "rebates.json"


@dataclass
class Rebate:
    """Represents a single mail-in rebate submission."""

    id: int
    product: str
    rebate_amount: float
    purchase_date: date
    submission_deadline: date
    status: str = "pending"  # pending, submitted, paid, expired
    submitted_date: date | None = None
    payout_date: date | None = None

    @property
    def is_overdue(self) -> bool:
        """Check if the submission deadline has passed."""
        return date.today() > self.submission_deadline and self.status != "submitted"

    @property
    def days_until_deadline(self) -> int | None:
        """Days remaining until submission deadline, or None if passed."""
        if date.today() > self.submission_deadline:
            return None
        return (self.submission_deadline - date.today()).days

    @property
    def days_since_submission(self) -> int | None:
        """Days since the rebate was submitted, if applicable."""
        if self.submitted_date is None:
            return None
        return (date.today() - self.submitted_date).days


def _date_to_str(d: date | None) -> str | None:
    """Convert a date to ISO string for JSON storage."""
    if d is None:
        return None
    return d.isoformat()


def _str_to_date(s: str | None) -> date | None:
    """Parse an ISO date string back to a date object."""
    if s is None:
        return None
    return date.fromisoformat(s)


def _rebate_to_dict(r: Rebate) -> dict:
    """Convert a Rebate to a dict suitable for JSON serialization."""
    d = asdict(r)
    # Convert date fields to ISO strings
    for field_name in ("purchase_date", "submission_deadline", "submitted_date", "payout_date"):
        if field_name in d and d[field_name] is not None:
            d[field_name] = _date_to_str(d[field_name])
    return d


def _dict_to_rebate(data: dict) -> Rebate:
    """Convert a dict from JSON to a Rebate, parsing date fields."""
    # Parse date fields
    for field_name in ("purchase_date", "submission_deadline", "submitted_date", "payout_date"):
        if field_name in data and data[field_name] is not None:
            data[field_name] = _str_to_date(data[field_name])
    # Filter to only known Rebate fields, popping any extras
    field_names = {"id", "product", "rebate_amount", "purchase_date", "submission_deadline", "status", "submitted_date", "payout_date"}
    kwargs = {k: v for k, v in data.items() if k in field_names}
    return Rebate(**kwargs)


def _load_rebates() -> list[Rebate]:
    """Load rebates from local JSON storage."""
    if not DATA_FILE.exists():
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        DATA_FILE.write_text("[]")
        return []
    try:
        with open(DATA_FILE) as f:
            data = json.load(f)
        return [_dict_to_rebate(item) for item in data]
    except (json.JSONDecodeError, KeyError, TypeError):
        return []


def _save_rebates(rebates: list[Rebate]) -> None:
    """Save rebates to local JSON storage."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump([_rebate_to_dict(r) for r in rebates], f, indent=2)


def add_rebate(
    product: str,
    rebate_amount: float,
    purchase_date: date,
    submission_deadline: date,
    rebate_id: int | None = None,
) -> Rebate:
    """Add a new rebate to storage."""
    rebates = _load_rebates()
    new_id = rebate_id if rebate_id is not None else max((r.id for r in rebates), default=0) + 1
    rebate = Rebate(
        id=new_id,
        product=product,
        rebate_amount=rebate_amount,
        purchase_date=purchase_date,
        submission_deadline=submission_deadline,
    )
    rebates.append(rebate)
    _save_rebates(rebates)
    return rebate


def get_rebates() -> list[Rebate]:
    """Get all rebates from storage."""
    return _load_rebates()


def get_upcoming(days: int = 30) -> list[Rebate]:
    """Get rebates with deadlines within the next *days* days."""
    rebates = _load_rebates()
    today = date.today()
    result = []
    for r in rebates:
        delta = (r.submission_deadline - today).days
        if 0 <= delta <= days and r.status != "paid":
            result.append(r)
    return sorted(result, key=lambda r: r.submission_deadline)


def mark_submitted(rebate_id: int) -> bool:
    """Mark a rebate as submitted."""
    rebates = _load_rebates()
    for r in rebates:
        if r.id == rebate_id:
            r.status = "submitted"
            r.submitted_date = date.today()
            _save_rebates(rebates)
            return True
    return False


def mark_paid(rebate_id: int) -> bool:
    """Mark a rebate as paid."""
    rebates = _load_rebates()
    for r in rebates:
        if r.id == rebate_id:
            r.status = "paid"
            r.payout_date = date.today()
            _save_rebates(rebates)
            return True
    return False


def remove_rebate(rebate_id: int) -> bool:
    """Remove a rebate from storage."""
    rebates = _load_rebates()
    new_rebates = [r for r in rebates if r.id != rebate_id]
    if len(new_rebates) < len(rebates):
        _save_rebates(new_rebates)
        return True
    return False