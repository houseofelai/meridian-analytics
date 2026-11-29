import pytest
from conftest import FERNLEAF, HARBOURLINE, auth

FEED_ROW = {
    "external_id": "FEED-1-777777",
    "date": "2026-11-20",
    "description": "Injected row",
    "counterparty": "Kestrel Foods",
    "category": "Sales",
    "type": "income",
    "amount": 10.0,
}


@pytest.mark.parametrize(
    "path",
    [
        "/api/accounts/1/transactions",
        "/api/accounts/1/categories",
        "/api/accounts/1/timeseries",
    ],
)
def test_users_cannot_read_another_account(client, path):
    # Isla belongs to Fernleaf (account 2), not Harbourline (account 1).
    resp = client.get(path, headers=auth(FERNLEAF))
    assert resp.status_code == 404


def test_users_cannot_import_into_another_account(client):
    resp = client.post(
        "/api/accounts/1/transactions/import",
        json={"transactions": [FEED_ROW]},
        headers=auth(FERNLEAF),
    )
    assert resp.status_code == 404

    rows = client.get(
        "/api/accounts/1/transactions?search=Injected", headers=auth(HARBOURLINE)
    ).json()
    assert rows == []


def test_unknown_account_looks_the_same_as_a_forbidden_one(client):
    forbidden = client.get("/api/accounts/1/transactions", headers=auth(FERNLEAF))
    missing = client.get("/api/accounts/999/transactions", headers=auth(FERNLEAF))
    assert forbidden.status_code == missing.status_code == 404
    assert forbidden.json() == missing.json()


def test_users_can_still_read_their_own_account(client):
    resp = client.get("/api/accounts/2/transactions", headers=auth(FERNLEAF))
    assert resp.status_code == 200
    assert resp.json()
