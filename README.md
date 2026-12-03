# Meridian Analytics

A lightweight financial analytics dashboard for small businesses: revenue,
expenses, net profit, monthly performance and recent transactions, with
filtering and currency conversion.

> **Demo project.** Every business, person, counterparty and figure in this
> repository is synthetic. There are no real customers, credentials, payment
> systems or external financial services.

## Stack

| Layer    | Technology                                   |
| -------- | -------------------------------------------- |
| API      | Python 3.12, FastAPI, SQLAlchemy, SQLite     |
| Web      | React 19, Vite, Recharts                     |
| Tests    | pytest, Vitest + Testing Library             |
| Quality  | Ruff (Python), ESLint (JavaScript)           |
| CI       | GitHub Actions (`.github/workflows/ci.yml`)  |

## Running locally

You need **Python 3.12+** and **Node.js 22+**.

### 1. API (http://localhost:8000)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

On first start the API creates `meridian.db` and loads the synthetic demo
data. Delete the file to regenerate it. Interactive API docs are at
http://localhost:8000/docs.

### 2. Dashboard (http://localhost:5173)

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

The dev server proxies `/api` requests to the API on port 8000.

### Demo sign-ins

Use the **Signed in as** menu in the top bar to switch between demo users.
Each user belongs to one fictional business:

| User             | Business                 | Base currency |
| ---------------- | ------------------------ | ------------- |
| Priya Natarajan  | Harbourline Logistics    | GBP           |
| Isla Brennan     | Fernleaf Design Studio   | GBP           |
| Mateo Rossi      | Copperkettle Bakery Co.  | EUR           |
| Hannah Lindqvist | Aldermoor Robotics       | USD           |

## Running the checks

```bash
# API
cd backend
pytest
ruff check . && ruff format --check .

# Dashboard
cd frontend
npm run lint
npm test
npm run build
```

CI runs the same checks on every pull request.

## Further documentation

- [Architecture](docs/architecture.md): how the pieces fit together and why
- [API reference](docs/api.md): endpoints, parameters and examples
- [Contributing](CONTRIBUTING.md): branch, test and pull request workflow

## Troubleshooting

- **Dashboard shows a "Request failed" error**: the API probably isn't
  running. Start it from `backend/` and refresh.
- **Figures look stale after changing `seed.py`**: delete
  `backend/meridian.db` and restart the API to regenerate the data.
- **`pytest` can't import `app`**: run `uvicorn` and `pytest` from inside
  `backend/`.

## Project layout

```
backend/
  app/
    main.py          FastAPI app and router registration
    models.py        Account, User, Transaction
    auth.py          Bearer-token auth for demo users
    reporting.py     KPI and monthly aggregations
    fx.py            Fixed-rate currency conversion
    seed.py          Synthetic demo data
    routers/         HTTP endpoints
  tests/
frontend/
  src/
    App.jsx          Dashboard page
    api.js           API client
    components/      KPI tiles, chart, filters, transactions table
```
