import pytest

from app import fx


def test_same_currency_is_identity():
    assert fx.convert(123.45, "GBP", "GBP") == 123.45
    assert fx.rate("EUR", "EUR") == 1.0


def test_currency_codes_are_case_insensitive():
    assert fx.convert(10, "gbp", "GBP") == 10


def test_gbp_to_usd_uses_the_published_rate():
    # 1 GBP = 1.27 USD in the reference table.
    assert fx.convert(100, "GBP", "USD") == 127.0


def test_usd_to_gbp_is_the_inverse():
    assert fx.convert(127, "USD", "GBP") == 100.0


def test_cross_rate_goes_via_gbp():
    # 117 EUR = 100 GBP = 127 USD
    assert fx.convert(117, "EUR", "USD") == 127.0


def test_round_trip_returns_original_amount():
    assert fx.convert(fx.convert(2500, "GBP", "JPY"), "JPY", "GBP") == 2500


def test_unknown_currency_raises():
    with pytest.raises(fx.UnsupportedCurrency):
        fx.convert(10, "GBP", "XYZ")


def test_rates_endpoint(client):
    rates = client.get("/api/fx/rates").json()
    assert rates["GBP"] == 1.0
    assert set(rates) == set(fx.SUPPORTED_CURRENCIES)


def test_convert_endpoint_validates_currency(client):
    resp = client.get("/api/fx/convert?amount=10&from=GBP&to=XYZ")
    assert resp.status_code == 422


def test_convert_endpoint(client):
    body = client.get("/api/fx/convert?amount=100&from=GBP&to=EUR").json()
    assert body["converted"] == 117.0
    assert body["rate"] == 1.17


def test_summary_in_foreign_currency_matches_reference_rate(client):
    headers = {"Authorization": "Bearer demo-harbourline-priya"}
    gbp = client.get("/api/accounts/1/summary", headers=headers).json()
    usd = client.get("/api/accounts/1/summary?currency=USD", headers=headers).json()
    assert usd["revenue"] == round(gbp["revenue"] * 1.27, 2)
    assert usd["revenue"] > gbp["revenue"]
