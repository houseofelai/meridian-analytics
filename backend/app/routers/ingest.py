"""Bank-feed ingestion.

The (simulated) upstream bank feed posts batches of settled transactions. Feeds
retry on timeouts, so the same batch can arrive more than once.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..auth import get_current_user
from ..db import get_db
from ..models import Account, Transaction, User
from ..schemas import FeedBatch, ImportResult

router = APIRouter(prefix="/api/accounts/{account_id}", tags=["ingest"])


@router.post("/transactions/import", response_model=ImportResult)
def import_transactions(
    account_id: int,
    batch: FeedBatch,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if db.get(Account, account_id) is None:
        raise HTTPException(404, "Account not found")

    # Feeds retry whole batches, so skip anything we have already stored.
    incoming_ids = [item.external_id for item in batch.transactions]
    already_stored = set(
        db.scalars(
            select(Transaction.external_id).where(
                Transaction.account_id == account_id,
                Transaction.external_id.in_(incoming_ids),
            )
        )
    )

    imported = skipped = 0
    for item in batch.transactions:
        if item.external_id in already_stored:
            skipped += 1
            continue
        db.add(Transaction(account_id=account_id, **item.model_dump()))
        imported += 1

    db.commit()
    return ImportResult(received=len(batch.transactions), imported=imported, skipped=skipped)
