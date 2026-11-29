import pytest

from app import fx


def test_same_currency_is_identity():
    assert fx.convert(123.45, "GBP", "GBP") == 123.45
    assert fx.rate("EUR", "EUR") == 1.0


def test_currency_codes_are_case_insensitive():
    assert fx.convert(10, "gbp", "GBP") == 10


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
