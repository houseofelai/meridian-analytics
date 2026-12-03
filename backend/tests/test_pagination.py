from conftest import HARBOURLINE, auth

URL = "/api/accounts/1/transactions"


def _get(client, query=""):
    return client.get(f"{URL}{query}", headers=auth(HARBOURLINE))


def test_first_page_has_default_size_and_total_header(client):
    resp = _get(client)
    assert len(resp.json()) == 50
    assert int(resp.headers["X-Total-Count"]) > 50


def test_pages_do_not_overlap(client):
    first = [r["id"] for r in _get(client, "?page=1&page_size=20").json()]
    second = [r["id"] for r in _get(client, "?page=2&page_size=20").json()]
    assert len(first) == len(second) == 20
    assert not set(first) & set(second)


def test_last_page_is_partial(client):
    total = int(_get(client).headers["X-Total-Count"])
    last_page = (total + 19) // 20
    rows = _get(client, f"?page={last_page}&page_size=20").json()
    assert len(rows) == total - (last_page - 1) * 20


def test_total_reflects_filters(client):
    resp = _get(client, "?category=Payroll")
    assert int(resp.headers["X-Total-Count"]) == len(
        _get(client, "?category=Payroll&page_size=1000").json()
    )
