from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from .. import fx, reporting
from ..auth import get_current_user
from ..db import get_db
from ..models import Account, User
from ..schemas import SummaryOut, UserOut

router = APIRouter(prefix="/api", tags=["accounts"])


@router.get("/me", response_model=UserOut)
def read_me(user: User = Depends(get_current_user)):
    return user


@router.get("/accounts/{account_id}/summary", response_model=SummaryOut)
def account_summary(
    account_id: int,
    currency: str | None = Query(default=None, min_length=3, max_length=3),
    start: date | None = None,
    end: date | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    account = db.get(Account, account_id)
    if account is None:
        raise HTTPException(404, "Account not found")

    target = (currency or account.base_currency).upper()
    if target not in fx.SUPPORTED_CURRENCIES:
        raise HTTPException(422, f"Unsupported currency: {target}")

    start, end = reporting.resolve_window(start, end)
    if start > end:
        raise HTTPException(422, "start must be on or before end")

    return reporting.summarize(db, account, target, start, end)
