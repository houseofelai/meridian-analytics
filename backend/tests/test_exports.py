import csv
import io

from conftest import COPPERKETTLE, HARBOURLINE, auth


def _rows(resp):
    return list(csv.reader(io.StringIO(resp.text)))


def test_export_returns_csv_attachment(client):
    resp = client.get("/api/accounts/1/transactions/export.csv", headers=auth(HARBOURLINE))
    assert resp.status_code == 200
    assert resp.headers["content-type"].startswith("text/csv")
    assert "attachment" in resp.headers["content-disposition"]

    rows = _rows(resp)
    assert rows[0] == [
        "date",
        "description",
        "counterparty",
        "category",
        "type",
        "amount",
        "currency",
    ]
    assert len(rows) > 100  # every transaction, not just one page


def test_export_respects_filters(client):
    resp = client.get(
        "/api/accounts/1/transactions/export.csv?type=expense&category=Rent",
        headers=auth(HARBOURLINE),
    )
    body = _rows(resp)[1:]
    assert body
    assert all(r[3] == "Rent" and r[4] == "expense" for r in body)


def test_export_uses_account_currency(client):
    resp = client.get("/api/accounts/3/transactions/export.csv", headers=auth(COPPERKETTLE))
    assert {r[6] for r in _rows(resp)[1:]} == {"EUR"}


def test_export_unknown_account(client):
    resp = client.get("/api/accounts/999/transactions/export.csv", headers=auth(HARBOURLINE))
    assert resp.status_code == 404
