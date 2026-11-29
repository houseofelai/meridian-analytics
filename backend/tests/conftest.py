import os

os.environ["MERIDIAN_DB_URL"] = "sqlite://"  # in-memory, must be set before importing the app

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.db import Base, SessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402
from app.seed import seed  # noqa: E402

HARBOURLINE = "demo-harbourline-priya"  # account 1, GBP
FERNLEAF = "demo-fernleaf-isla"  # account 2, GBP
COPPERKETTLE = "demo-copperkettle-mateo"  # account 3, EUR


def auth(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    with SessionLocal() as db:
        seed(db)
    with TestClient(app) as test_client:
        yield test_client
