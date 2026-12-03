from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class AccountOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    industry: str
    base_currency: str


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    account: AccountOut


class TransactionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    external_id: str | None
    date: date
    description: str
    counterparty: str
    category: str
    type: Literal["income", "expense"]
    amount: float


class SummaryOut(BaseModel):
    currency: str
    revenue: float
    expenses: float
    net_profit: float
    transaction_count: int


class MonthPoint(BaseModel):
    month: str  # YYYY-MM
    revenue: float
    expenses: float
    net_profit: float


class TimeseriesOut(BaseModel):
    currency: str
    points: list[MonthPoint]


class FeedTransaction(BaseModel):
    external_id: str = Field(min_length=1, max_length=64)
    date: date
    description: str = Field(max_length=200)
    counterparty: str = Field(max_length=120)
    category: str = Field(max_length=60)
    type: Literal["income", "expense"]
    amount: float = Field(gt=0)


class FeedBatch(BaseModel):
    transactions: list[FeedTransaction]


class ImportResult(BaseModel):
    received: int
    imported: int
    skipped: int = 0


class ConversionOut(BaseModel):
    amount: float
    from_currency: str
    to_currency: str
    converted: float
    rate: float
