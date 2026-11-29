from datetime import date
from typing import Literal

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..auth import get_current_user, require_account_access
from ..db import get_db
from ..models import Transaction, User
from ..schemas import TransactionOut

router = APIRouter(
    prefix="/api/accounts/{account_id}",
    tags=["transactions"],
    dependencies=[Depends(require_account_access)],
)


@router.get("/transactions", response_model=list[TransactionOut])
def list_transactions(
    account_id: int,
    type: Literal["income", "expense"] | None = None,
    category: str | None = None,
    search: str | None = None,
    start: date | None = None,
    end: date | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Transactions for an account, newest first, with optional filters."""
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
    if start:
        query = query.where(Transaction.date >= start)
    if end:
        query = query.where(Transaction.date <= end)

    query = query.order_by(Transaction.date.desc(), Transaction.id.desc())

    return db.scalars(query).all()


@router.get("/categories", response_model=list[str])
def list_categories(
    account_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    query = (
        select(Transaction.category)
        .where(Transaction.account_id == account_id)
        .distinct()
        .order_by(Transaction.category)
    )
    return db.scalars(query).all()
