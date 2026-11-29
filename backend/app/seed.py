"""Synthetic demo data.

Everything here is invented: the businesses, the people, the counterparties and
every amount. Values are generated from a fixed random seed so the dashboard
looks the same on every machine; dates are relative to today so the most
recent periods always have data.
"""

import random
from datetime import date, timedelta

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from .db import Base, engine
from .models import Account, Transaction, User

ACCOUNTS = [
    # name, industry, base currency, monthly revenue scale
    ("Harbourline Logistics", "Freight & logistics", "GBP", 180_000),
    ("Fernleaf Design Studio", "Creative agency", "GBP", 42_000),
    ("Copperkettle Bakery Co.", "Food & hospitality", "EUR", 65_000),
    ("Aldermoor Robotics", "Industrial automation", "USD", 240_000),
]

USERS = [
    # name, email, token, account index
    ("Priya Natarajan", "priya@harbourline.example", "demo-harbourline-priya", 0),
    ("Tom Okafor", "tom@harbourline.example", "demo-harbourline-tom", 0),
    ("Isla Brennan", "isla@fernleaf.example", "demo-fernleaf-isla", 1),
    ("Mateo Rossi", "mateo@copperkettle.example", "demo-copperkettle-mateo", 2),
    ("Hannah Lindqvist", "hannah@aldermoor.example", "demo-aldermoor-hannah", 3),
]

INCOME = {
    "Sales": ["Order #{n}", "Invoice INV-{n}", "Wholesale order {n}"],
    "Subscriptions": ["Monthly plan renewal", "Annual support contract"],
    "Consulting": ["Project milestone {n}", "Advisory retainer"],
}

EXPENSES = {
    "Payroll": ["Monthly payroll run"],
    "Rent": ["Office and warehouse rent"],
    "Software": ["Accounting software licence", "Cloud hosting", "Design tools"],
    "Marketing": ["Trade show stand", "Online advertising", "Brochure printing"],
    "Travel": ["Client visit travel", "Team offsite"],
    "Utilities": ["Electricity", "Broadband and phones"],
    "Suppliers": ["Raw materials order {n}", "Packaging supplies", "Equipment servicing"],
}

COUNTERPARTIES = [
    "Brightwater Retail",
    "Kestrel Foods",
    "Orbis Manufacturing",
    "Lanternfish Media",
    "Pellow & Daughters",
    "Silverbirch Hotels",
    "Quayside Property",
    "Northgate Utilities",
    "Tamarind Software",
    "Halcyon Travel",
]

MONTHS_OF_HISTORY = 15


def _transactions_for(account_id: int, scale: int, rng: random.Random, today: date):
    rows = []
    start = today - timedelta(days=MONTHS_OF_HISTORY * 30)
    day = start
    n = 1000
    while day <= today:
        # A few income events most days; expenses less often but larger.
        for _ in range(rng.choice([0, 1, 1, 2])):
            category = rng.choice(list(INCOME))
            n += 1
            rows.append(
                Transaction(
                    account_id=account_id,
                    external_id=f"FEED-{account_id}-{n}",
                    date=day,
                    description=rng.choice(INCOME[category]).format(n=n),
                    counterparty=rng.choice(COUNTERPARTIES),
                    category=category,
                    type="income",
                    amount=round(rng.uniform(0.2, 1.4) * scale / 30, 2),
                )
            )
        if rng.random() < 0.45:
            category = rng.choice(list(EXPENSES))
            n += 1
            rows.append(
                Transaction(
                    account_id=account_id,
                    external_id=f"FEED-{account_id}-{n}",
                    date=day,
                    description=rng.choice(EXPENSES[category]).format(n=n),
                    counterparty=rng.choice(COUNTERPARTIES),
                    category=category,
                    type="expense",
                    amount=round(rng.uniform(0.3, 2.2) * scale / 26, 2),
                )
            )
        day += timedelta(days=1)
    return rows


def seed(db: Session, today: date | None = None) -> None:
    """Create tables and load demo data if the database is empty."""
    Base.metadata.create_all(bind=db.get_bind())
    if db.scalar(select(func.count(Account.id))):
        return

    today = today or date.today()
    rng = random.Random(20261129)

    accounts = []
    for name, industry, currency, _scale in ACCOUNTS:
        account = Account(name=name, industry=industry, base_currency=currency)
        db.add(account)
        accounts.append(account)
    db.flush()

    for name, email, token, idx in USERS:
        db.add(User(name=name, email=email, api_token=token, account_id=accounts[idx].id))

    for account, (_, _, _, scale) in zip(accounts, ACCOUNTS, strict=True):
        db.add_all(_transactions_for(account.id, scale, rng, today))

    db.commit()


if __name__ == "__main__":
    from .db import SessionLocal

    Base.metadata.create_all(bind=engine)
    with SessionLocal() as session:
        seed(session)
    print("Seeded demo data.")
