from datetime import date

from conftest import COPPERKETTLE, HARBOURLINE, auth


def test_health(client):
    assert client.get("/api/health").json() == {"status": "ok"}


def test_requests_without_token_are_rejected(client):
    assert client.get("/api/me").status_code == 401
    assert client.get("/api/me", headers=auth("not-a-real-token")).status_code == 401


def test_me_returns_user_and_account(client):
    body = client.get("/api/me", headers=auth(HARBOURLINE)).json()
    assert body["name"] == "Priya Natarajan"
    assert body["account"]["name"] == "Harbourline Logistics"
    assert body["account"]["base_currency"] == "GBP"


def test_summary_in_base_currency(client):
    body = client.get("/api/accounts/1/summary", headers=auth(HARBOURLINE)).json()
    assert body["currency"] == "GBP"
    assert body["revenue"] > 0
    assert body["expenses"] > 0
    assert body["net_profit"] == round(body["revenue"] - body["expenses"], 2)
    assert body["transaction_count"] > 0


def test_summary_rejects_unknown_currency(client):
    resp = client.get("/api/accounts/1/summary?currency=XYZ", headers=auth(HARBOURLINE))
    assert resp.status_code == 422


def test_timeseries_has_monthly_points(client):
    body = client.get("/api/accounts/3/timeseries", headers=auth(COPPERKETTLE)).json()
    assert body["currency"] == "EUR"
    months = [p["month"] for p in body["points"]]
    assert months == sorted(months)
    assert len(months) >= 12


def test_transactions_are_newest_first(client):
    rows = client.get("/api/accounts/1/transactions", headers=auth(HARBOURLINE)).json()
    dates = [r["date"] for r in rows]
    assert dates == sorted(dates, reverse=True)


def test_transactions_filter_by_type_and_category(client):
    rows = client.get(
        "/api/accounts/1/transactions?type=expense&category=Payroll",
        headers=auth(HARBOURLINE),
    ).json()
    assert rows
    assert all(r["type"] == "expense" and r["category"] == "Payroll" for r in rows)


def test_transactions_search(client):
    rows = client.get(
        "/api/accounts/1/transactions?search=retainer", headers=auth(HARBOURLINE)
    ).json()
    assert rows
    assert all("retainer" in r["description"].lower() for r in rows)


def test_transactions_filter_by_date_range(client):
    rows = client.get(
        "/api/accounts/1/transactions?start=2026-01-01&end=2026-01-31",
        headers=auth(HARBOURLINE),
    ).json()
    for r in rows:
        assert date(2026, 1, 1) <= date.fromisoformat(r["date"]) <= date(2026, 1, 31)


def test_categories(client):
    categories = client.get("/api/accounts/1/categories", headers=auth(HARBOURLINE)).json()
    assert "Payroll" in categories
    assert categories == sorted(categories)


def test_import_adds_feed_transactions(client):
    batch = {
        "transactions": [
            {
                "external_id": "FEED-1-900001",
                "date": "2026-11-20",
                "description": "Invoice INV-900001",
                "counterparty": "Kestrel Foods",
                "category": "Sales",
                "type": "income",
                "amount": 1250.00,
            }
        ]
    }
    resp = client.post("/api/accounts/1/transactions/import", json=batch, headers=auth(HARBOURLINE))
    assert resp.status_code == 200
    assert resp.json() == {"received": 1, "imported": 1, "skipped": 0}

    rows = client.get(
        "/api/accounts/1/transactions?search=INV-900001", headers=auth(HARBOURLINE)
    ).json()
    assert len(rows) == 1
