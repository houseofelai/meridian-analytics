# API reference

All endpoints are under `/api`. Interactive documentation is served at
`/docs` when the API is running.

Authenticated endpoints expect a demo token:

```
Authorization: Bearer demo-harbourline-priya
```

## Accounts

| Method | Path                               | Description                           |
| ------ | ---------------------------------- | ------------------------------------- |
| GET    | `/api/me`                          | The signed-in user and their account  |
| GET    | `/api/accounts/{id}/summary`       | Revenue, expenses, net profit, count  |
| GET    | `/api/accounts/{id}/timeseries`    | Monthly revenue, expenses, net profit |

Both reporting endpoints accept `currency`: `GBP`, `USD`, `EUR`, `CAD`, or
`JPY`. The default is the account's base currency.

The reporting window runs from 365 days before the current date through the
current date, inclusive. The timeseries can return up to 13 calendar-month
buckets and only includes months with transactions.

## Transactions

| Method | Path                                        | Description                     |
| ------ | ------------------------------------------- | ------------------------------- |
| GET    | `/api/accounts/{id}/transactions`           | Newest first                    |
| GET    | `/api/accounts/{id}/categories`             | Distinct categories             |
| POST   | `/api/accounts/{id}/transactions/import`    | Import a bank-feed batch        |

`GET /transactions` filters: `type` (`income` or `expense`), `category`,
`search` (description or counterparty), `start` and `end` (ISO dates,
inclusive).

Import body:

```json
{
  "transactions": [
    {
      "external_id": "FEED-1-900001",
      "date": "2026-11-20",
      "description": "Invoice INV-900001",
      "counterparty": "Kestrel Foods",
      "category": "Sales",
      "type": "income",
      "amount": 1250.0
    }
  ]
}
```

## Currency

| Method | Path                                   | Description                       |
| ------ | -------------------------------------- | --------------------------------- |
| GET    | `/api/fx/rates`                        | Units of each currency per 1 GBP  |
| GET    | `/api/fx/convert?amount=&from=&to=`    | Convert an amount                 |

No authentication is required for the currency endpoints.

## Errors

| Status | Meaning                                    |
| ------ | ------------------------------------------ |
| 401    | Missing or invalid token                   |
| 404    | Account not found                          |
| 422    | Invalid parameter (e.g. unknown currency)  |
