"""Very small bearer-token auth for the demo.

Each seeded user has a static API token (see seed.py). The frontend lets you pick
which demo user you are signed in as. There are no passwords and no real users.
"""

from fastapi import Depends, Header, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from .db import get_db
from .models import User


def get_current_user(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> User:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Missing bearer token")

    token = authorization.split(" ", 1)[1].strip()
    user = db.scalar(select(User).where(User.api_token == token))
    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token")
    return user


def require_account_access(
    account_id: int,
    user: User = Depends(get_current_user),
) -> User:
    """Reject requests for an account the signed-in user does not belong to.

    Responds with 404 rather than 403 so callers cannot probe which account IDs exist.
    """
    if user.account_id != account_id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Account not found")
    return user
