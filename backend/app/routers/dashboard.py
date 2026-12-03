from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from .. import fx, reporting
from ..auth import get_current_user, require_account_access
from ..db import get_db
from ..models import Account, User
from ..schemas import TimeseriesOut

router = APIRouter(
    prefix="/api/accounts/{account_id}",
    tags=["dashboard"],
    dependencies=[Depends(require_account_access)],
)


@router.get("/timeseries", response_model=TimeseriesOut)
def account_timeseries(
    account_id: int,
    currency: str | None = Query(default=None, min_length=3, max_length=3),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    account = db.get(Account, account_id)
    if account is None:
        raise HTTPException(404, "Account not found")

    target = (currency or account.base_currency).upper()
    if target not in fx.SUPPORTED_CURRENCIES:
        raise HTTPException(422, f"Unsupported currency: {target}")

    start, end = reporting.default_window()
    return reporting.monthly_series(db, account, target, start, end)
