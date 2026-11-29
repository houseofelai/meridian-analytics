from fastapi import APIRouter, HTTPException, Query

from .. import fx
from ..schemas import ConversionOut

router = APIRouter(prefix="/api/fx", tags=["fx"])


@router.get("/rates", response_model=dict[str, float])
def list_rates():
    """Reference rates: units of each currency per 1 GBP."""
    return fx.RATES_PER_GBP


@router.get("/convert", response_model=ConversionOut)
def convert(
    amount: float = Query(ge=0),
    from_currency: str = Query(alias="from", min_length=3, max_length=3),
    to_currency: str = Query(alias="to", min_length=3, max_length=3),
):
    try:
        converted = fx.convert(amount, from_currency, to_currency)
        rate = fx.rate(from_currency, to_currency)
    except fx.UnsupportedCurrency as exc:
        raise HTTPException(422, f"Unsupported currency: {exc}") from exc

    return ConversionOut(
        amount=amount,
        from_currency=from_currency.upper(),
        to_currency=to_currency.upper(),
        converted=converted,
        rate=round(rate, 6),
    )
