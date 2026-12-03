from conftest import HARBOURLINE, auth

BATCH = {
    "transactions": [
        {
            "external_id": "FEED-1-880001",
            "date": "2026-11-21",
            "description": "Invoice INV-880001",
            "counterparty": "Orbis Manufacturing",
            "category": "Sales",
            "type": "income",
            "amount": 4800.00,
        },
        {
            "external_id": "FEED-1-880002",
            "date": "2026-11-21",
            "description": "Packaging supplies",
            "counterparty": "Pellow & Daughters",
            "category": "Suppliers",
            "type": "expense",
            "amount": 615.40,
        },
    ]
}


def _summary(client):
    return client.get("/api/accounts/1/summary", headers=auth(HARBOURLINE)).json()


def _import(client, batch):
    return client.post("/api/accounts/1/transactions/import", json=batch, headers=auth(HARBOURLINE))


def test_retried_batch_is_not_double_counted(client):
    first = _import(client, BATCH).json()
    after_first = _summary(client)

    second = _import(client, BATCH).json()
    after_second = _summary(client)

    assert first == {"received": 2, "imported": 2, "skipped": 0}
    assert second == {"received": 2, "imported": 0, "skipped": 2}
    assert after_second == after_first


def test_partially_new_batch_imports_only_new_rows(client):
    _import(client, {"transactions": BATCH["transactions"][:1]})
    result = _import(client, BATCH).json()
    assert result == {"received": 2, "imported": 1, "skipped": 1}


def test_seeded_feed_ids_are_recognised(client):
    existing = client.get("/api/accounts/1/transactions", headers=auth(HARBOURLINE)).json()[0]
    replay = {
        "transactions": [
            {
                "external_id": existing["external_id"],
                "date": existing["date"],
                "description": existing["description"],
                "counterparty": existing["counterparty"],
                "category": existing["category"],
                "type": existing["type"],
                "amount": existing["amount"],
            }
        ]
    }
    assert _import(client, replay).json()["skipped"] == 1
