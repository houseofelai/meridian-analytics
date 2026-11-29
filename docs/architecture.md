# Architecture

Meridian is a two-tier app: a FastAPI service backed by SQLite, and a React
single-page dashboard that talks to it over JSON.

```
Browser (React + Recharts)
   │  fetch /api/...   (Vite dev server proxies to :8000)
   ▼
FastAPI routers ──► reporting.py ──► fx.py
   │                     │
   ▼                     ▼
SQLAlchemy models ──► SQLite (meridian.db)
```

## Backend

| Module         | Responsibility                                                   |
| -------------- | ---------------------------------------------------------------- |
| `main.py`      | Creates the app, registers routers, seeds data on startup        |
| `models.py`    | `Account`, `User`, `Transaction`                                 |
| `auth.py`      | Resolves the bearer token to a `User`                            |
| `reporting.py` | Summary KPIs and monthly series for a date window                |
| `fx.py`        | Converts between currencies using a fixed reference table        |
| `seed.py`      | Generates the synthetic businesses, users and transactions       |
| `routers/`     | One module per area: accounts, dashboard, transactions, ingest, fx |

### Data model

- An **account** is a fictional business with a base currency.
- A **user** belongs to exactly one account and authenticates with a static
  demo token.
- A **transaction** belongs to an account. Amounts are positive and stored in
  the account's base currency; `type` is `income` or `expense`.
  Transactions that arrive from the bank feed carry an `external_id`.

### Reporting

The dashboard KPIs and chart cover the trailing twelve months by default.
Totals are summed in the base currency and converted once at the end, so
converted figures stay consistent between the tiles and the chart.

## Frontend

`App.jsx` holds page state (signed-in user, reporting currency, filters) and
loads data through `api.js`. Presentational components live in
`src/components/`. Formatting helpers are in `src/format.js`.

## Design decisions

- **SQLite and a seed script** keep setup to two commands and make every
  machine show identical figures.
- **Fixed FX rates** avoid any dependency on an external financial service
  and keep demo numbers reproducible.
- **Static demo tokens** stand in for real authentication. They are not a
  pattern to copy into production.
