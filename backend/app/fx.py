"""Currency conversion using a fixed reference rate table.

Meridian deliberately does not call any external FX service. Rates are a static
snapshot so that demo figures are reproducible.

RATES_PER_GBP maps a currency code to how many units of that currency one
pound sterling buys, e.g. 1 GBP = 1.27 USD.
"""

RATES_PER_GBP: dict[str, float] = {
    "GBP": 1.0,
    "USD": 1.27,
    "EUR": 1.17,
    "CAD": 1.73,
    "JPY": 190.0,
}

SUPPORTED_CURRENCIES = tuple(RATES_PER_GBP)


class UnsupportedCurrency(ValueError):
    pass


def _check(code: str) -> str:
    code = code.upper()
    if code not in RATES_PER_GBP:
        raise UnsupportedCurrency(code)
    return code


def rate(from_currency: str, to_currency: str) -> float:
    """How many units of `to_currency` one unit of `from_currency` is worth."""
    from_currency, to_currency = _check(from_currency), _check(to_currency)
    # Go via GBP: divide out the source currency, then multiply into the target.
    return RATES_PER_GBP[to_currency] / RATES_PER_GBP[from_currency]


def convert(amount: float, from_currency: str, to_currency: str) -> float:
    return round(amount * rate(from_currency, to_currency), 2)
