from datetime import date
from typing import Literal

from fastapi import APIRouter, Depends, Response
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..auth import get_current_user
from ..db import get_db
from ..models import Transaction, User
from ..schemas import TransactionOut

router = APIRouter(prefix="/api/accounts/{account_id}", tags=["transactions"])


@router.get("/transactions", response_model=list[TransactionOut])
def list_transactions(
    account_id: int,
    type: Literal["income", "expense"] | None = None,
    category: str | None = None,
    search: str | None = None,
    start: date | None = None,
    end: date | None = None,
    page: int = 1,
    page_size: int = 50,
    response: Response = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Transactions for an account, newest first, with optional filters.

    Results are paginated; the total number of matching rows is returned in the
    X-Total-Count header so the response body stays a plain list.
    """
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

    total = db.scalar(select(func.count()).select_from(query.order_by(None).subquery()))
    response.headers["X-Total-Count"] = str(total)
    return db.scalars(query.offset((page - 1) * page_size).limit(page_size)).all()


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
