"""CSV export of an account's transactions, for spreadsheets and accountants."""

import csv
import io
from datetime import date
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..auth import get_current_user
from ..db import get_db
from ..models import Account, Transaction, User

router = APIRouter(prefix="/api/accounts/{account_id}", tags=["exports"])

COLUMNS = ["date", "description", "counterparty", "category", "type", "amount", "currency"]


@router.get("/transactions/export.csv")
def export_transactions_csv(
    account_id: int,
    type: Literal["income", "expense"] | None = None,
    category: str | None = None,
    search: str | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Download transactions as CSV, using the same filters as the transactions table."""
    account = db.get(Account, account_id)
    if account is None:
        raise HTTPException(404, "Account not found")

    query = select(Transaction).where(Transaction.account_id == account_id)
    if type:
        query = query.where(Transaction.type == type)
    if category:
        query = query.where(Transaction.category == category)
    if search:
        pattern = f"%{search}%"
        query = query.where(
            Transaction.description.ilike(pattern) | Transaction.counterparty.ilike(pattern)
        )
    query = query.order_by(Transaction.date.desc(), Transaction.id.desc())

    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(COLUMNS)
    for row in db.scalars(query):
        writer.writerow(
            [
                row.date.isoformat(),
                row.description,
                row.counterparty,
                row.category,
                row.type,
                f"{row.amount:.2f}",
                account.base_currency,
            ]
        )

    filename = f"meridian-transactions-{account_id}-{date.today().isoformat()}.csv"
    return StreamingResponse(
        iter([buffer.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
