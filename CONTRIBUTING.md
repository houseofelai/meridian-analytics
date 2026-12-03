# Contributing to Meridian Analytics

Thanks for helping out. This guide covers the day-to-day workflow; see the
[README](README.md) for first-time setup.

## Development workflow

1. Create a branch from `main` named after the change, e.g. `fix/fx-rounding`
   or `feat/budget-alerts`.
2. Start the API from `backend/`:

   ```bash
   uvicorn app.main:app --reload
   ```

3. Start the dashboard from `frontend/`:

   ```bash
   npm run dev
   ```

4. Make your change, with tests (see below).
5. Open a pull request against `main`. CI must pass before merging.

## Tests and checks

Run these from the repository root before pushing. CI runs the same checks.

| Area      | Command                                                 |
| --------- | ------------------------------------------------------- |
| API tests | `(cd backend && pytest)`                                |
| API lint  | `(cd backend && ruff check . && ruff format --check .)` |
| Web lint  | `(cd frontend && npm run lint)`                         |
| Web tests | `(cd frontend && npm test)`                             |
| Web build | `(cd frontend && npm run build)`                        |

New endpoints need API tests in `backend/tests/`. New components with logic
need a Vitest test next to the component (`Component.test.jsx`).

## Conventions

- **Money** is stored as a positive amount in the account's base currency,
  with `type` set to `income` or `expense`.
- **Currency conversion** goes through `app/fx.py`. Never hard-code a rate
  anywhere else.
- **Demo data only.** Never add real customer data, credentials or calls to
  external financial services. Extend `app/seed.py` instead.
- Python is formatted with Ruff (line length 100). JavaScript follows the
  ESLint config in `frontend/eslint.config.js`.

## Pull requests

Keep pull requests focused on one change. In the description, explain what
changed, why, and how you tested it. Link any related issue.
