from datetime import date, timedelta

from conftest import HARBOURLINE, auth


def _get(client, path):
    return client.get(path, headers=auth(HARBOURLINE))


def test_summary_defaults_to_trailing_twelve_months(client):
    default = _get(client, "/api/accounts/1/summary").json()
    start = (date.today() - timedelta(days=365)).isoformat()
    explicit = _get(client, f"/api/accounts/1/summary?start={start}").json()
    assert default == explicit


def test_summary_for_a_shorter_range_counts_fewer_transactions(client):
    start = (date.today() - timedelta(days=30)).isoformat()
    last_30 = _get(client, f"/api/accounts/1/summary?start={start}").json()
    full = _get(client, "/api/accounts/1/summary").json()
    assert 0 < last_30["transaction_count"] < full["transaction_count"]


def test_timeseries_respects_range(client):
    body = _get(client, "/api/accounts/1/timeseries?start=2026-06-01&end=2026-08-31").json()
    assert [p["month"] for p in body["points"]] == ["2026-06", "2026-07", "2026-08"]


def test_inverted_range_is_rejected(client):
    for path in ("summary", "timeseries"):
        resp = _get(client, f"/api/accounts/1/{path}?start=2026-09-01&end=2026-08-01")
        assert resp.status_code == 422, path
