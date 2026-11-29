"""Aggregations behind the dashboard KPIs and charts."""

from collections import defaultdict
from datetime import date, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from . import fx
from .models import Account, Transaction

DEFAULT_WINDOW_DAYS = 365


def default_window(today: date | None = None) -> tuple[date, date]:
    """The dashboard shows the trailing twelve months unless told otherwise."""
    today = today or date.today()
    return today - timedelta(days=DEFAULT_WINDOW_DAYS), today


def resolve_window(start: date | None, end: date | None) -> tuple[date, date]:
    """Fill in whichever end of the range is missing from the default window."""
    default_start, default_end = default_window()
    return start or default_start, end or default_end


def _transactions(db: Session, account_id: int, start: date, end: date):
    query = select(Transaction).where(
        Transaction.account_id == account_id,
        Transaction.date >= start,
        Transaction.date <= end,
    )
    return db.scalars(query).all()


def summarize(db: Session, account: Account, currency: str, start: date, end: date) -> dict:
    revenue = expenses = 0.0
    rows = _transactions(db, account.id, start, end)
    for row in rows:
        if row.type == "income":
            revenue += row.amount
        else:
            expenses += row.amount

    revenue = fx.convert(revenue, account.base_currency, currency)
    expenses = fx.convert(expenses, account.base_currency, currency)
    return {
        "currency": currency,
        "revenue": revenue,
        "expenses": expenses,
        "net_profit": round(revenue - expenses, 2),
        "transaction_count": len(rows),
    }


def monthly_series(db: Session, account: Account, currency: str, start: date, end: date) -> dict:
    buckets: dict[str, dict[str, float]] = defaultdict(lambda: {"revenue": 0.0, "expenses": 0.0})
    for row in _transactions(db, account.id, start, end):
        key = row.date.strftime("%Y-%m")
        field = "revenue" if row.type == "income" else "expenses"
        buckets[key][field] += row.amount

    points = []
    for month in sorted(buckets):
        revenue = fx.convert(buckets[month]["revenue"], account.base_currency, currency)
        expenses = fx.convert(buckets[month]["expenses"], account.base_currency, currency)
        points.append(
            {
                "month": month,
                "revenue": revenue,
                "expenses": expenses,
                "net_profit": round(revenue - expenses, 2),
            }
        )
    return {"currency": currency, "points": points}
