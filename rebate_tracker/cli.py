"""CLI entry point for the Rebate Tracker application."""

import click
from datetime import date

from .rebate import add_rebate, get_rebates, get_upcoming, mark_submitted, mark_paid, remove_rebate, Rebate


@click.group()
def cli():
    """Rebate Tracker CLI - track mail-in rebates and cash-back offers locally."""
    pass


@cli.command()
@click.option("--product", prompt="Product name", help="Name of the product with rebate")
@click.option("--amount", default=50.0, type=float, help="Rebate amount in dollars")
@click.option("--purchase-date", type=click.DateTime(formats=["%Y-%m-%d"]), help="Purchase date (YYYY-MM-DD)")
@click.option("--deadline", type=click.DateTime(formats=["%Y-%m-%d"]), help="Submission deadline (YYYY-MM-DD)")
def add(product, amount, purchase_date, deadline):
    """Add a new rebate to track."""
    if not purchase_date or not deadline:
        click.echo("Both --purchase-date and --deadline are required.")
        return
    purchase = date(*purchase_date.timetuple()[:3])
    deadline_date = date(*deadline.timetuple()[:3])
    rebate = add_rebate(product, amount, purchase, deadline_date)
    click.echo(f"Added rebate for {rebate.product}: ${rebate.rebate_amount} (deadline: {rebate.submission_deadline})")


@cli.command()
def list():
    """List all tracked rebates."""
    rebates = get_rebates()
    if not rebates:
        click.echo("No rebates found.")
        return
    for r in rebates:
        status_str = f"{r.status}"
        if r.status == "pending":
            dl = r.days_until_deadline
            status_str = f"pending {dl}d left" if dl is not None else "pending (deadline passed)"
        elif r.status == "submitted":
            ds = r.days_since_submission
            status_str = f"submitted {ds}d ago" if ds is not None else "submitted"
        elif r.status == "paid":
            status_str = f"paid on {r.payout_date}"
        click.echo(f"ID {r.id}: {r.product} — ${r.rebate_amount} — {status_str}")


@cli.command()
def upcoming():
    """Show rebates with deadlines within 30 days."""
    rebates = get_upcoming(30)
    if not rebates:
        click.echo("No upcoming rebate deadlines.")
        return
    for r in rebates:
        dl = r.days_until_deadline
        print(f"ID {r.id}: {r.product} — deadline {r.submission_deadline} ({dl} days remaining)")


@cli.command()
def status():
    """Show status summary of all rebates."""
    rebates = get_rebates()
    if not rebates:
        click.echo("No rebates found.")
        return
    total = sum(r.rebate_amount for r in rebates)
    paid = sum(r.rebate_amount for r in rebates if r.status == "paid")
    pending = sum(r.rebate_amount for r in rebates if r.status == "pending")
    click.echo(f"Total rebates: {len(rebates)}")
    click.echo(f"Total amount: ${total:.2f}")
    click.echo(f"Paid: ${paid:.2f}")
    click.echo(f"Pending: ${pending:.2f}")


@cli.command()
@click.argument("rebate_id", type=int)
def remove(rebate_id):
    """Remove a rebate by ID."""
    if remove_rebate(rebate_id):
        click.echo(f"Removed rebate ID {rebate_id}.")
    else:
        click.echo(f"Rebate ID {rebate_id} not found.")


@cli.command()
@click.argument("rebate_id", type=int)
def submit(rebate_id):
    """Mark a rebate as submitted."""
    if mark_submitted(rebate_id):
        click.echo(f"Rebate ID {rebate_id} marked as submitted.")
    else:
        click.echo(f"Rebate ID {rebate_id} not found.")


@cli.command()
@click.argument("rebate_id", type=int)
def pay(rebate_id):
    """Mark a rebate as paid."""
    if mark_paid(rebate_id):
        click.echo(f"Rebate ID {rebate_id} marked as paid.")
    else:
        click.echo(f"Rebate ID {rebate_id} not found.")