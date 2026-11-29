import { useEffect, useState } from 'react'
import {
  fetchCategories,
  fetchMe,
  fetchSummary,
  fetchTimeseries,
  fetchTransactions,
} from './api.js'
import KpiTiles from './components/KpiTiles.jsx'
import PerformanceChart from './components/PerformanceChart.jsx'
import Toolbar from './components/Toolbar.jsx'
import TransactionsTable from './components/TransactionsTable.jsx'
import { CURRENCIES, DEMO_USERS } from './demoUsers.js'
import DateRangePicker from './components/DateRangePicker.jsx'
import { DEFAULT_RANGE, labelFor, rangeFor } from './dateRanges.js'

const EMPTY_FILTERS = { search: '', type: '', category: '' }

export default function App() {
  const [token, setToken] = useState(DEMO_USERS[0].token)
  const [me, setMe] = useState(null)
  const [currency, setCurrency] = useState('')
  const [error, setError] = useState(null)

  // Who am I, and which account do I belong to?
  useEffect(() => {
    let cancelled = false
    fetchMe(token)
      .then((user) => {
        if (cancelled) return
        setMe(user)
        setCurrency(user.account.base_currency)
      })
      .catch((err) => !cancelled && setError(err.message))
    return () => {
      cancelled = true
    }
  }, [token])

  const accountId = me?.account.id

  // KPI tiles and performance chart.
  const [summary, setSummary] = useState(null)
  const [series, setSeries] = useState(null)
  const [range, setRange] = useState(DEFAULT_RANGE)

  useEffect(() => {
    if (!accountId || !currency) return
    let cancelled = false
    const options = { currency, ...rangeFor(range) }
    Promise.all([
      fetchSummary(token, accountId, options),
      fetchTimeseries(token, accountId, options),
    ])
      .then(([nextSummary, nextSeries]) => {
        if (cancelled) return
        setSummary(nextSummary)
        setSeries(nextSeries)
      })
      .catch((err) => !cancelled && setError(err.message))
    return () => {
      cancelled = true
    }
  }, [token, accountId, currency, range])

  // Recent transactions with filters.
  const [filters, setFilters] = useState(EMPTY_FILTERS)
  const [categories, setCategories] = useState([])
  const [rows, setRows] = useState(null)

  useEffect(() => {
    if (!accountId) return
    let cancelled = false
    fetchCategories(token, accountId)
      .then((list) => !cancelled && setCategories(list))
      .catch((err) => !cancelled && setError(err.message))
    return () => {
      cancelled = true
    }
  }, [token, accountId])

  useEffect(() => {
    if (!accountId) return
    let cancelled = false
    fetchTransactions(token, accountId, filters)
      .then((list) => !cancelled && setRows(list))
      .catch((err) => !cancelled && setError(err.message))
    return () => {
      cancelled = true
    }
  }, [token, accountId, filters])

  const switchUser = (nextToken) => {
    setMe(null)
    setSummary(null)
    setSeries(null)
    setRows(null)
    setFilters(EMPTY_FILTERS)
    setToken(nextToken)
  }

  return (
    <div className="app">
      <header className="topbar">
        <div className="brand">
          <span className="brand__mark" aria-hidden="true">◆</span>
          Meridian Analytics
        </div>
        <div className="topbar__controls">
          <label>
            Signed in as
            <select value={token} onChange={(e) => switchUser(e.target.value)}>
              {DEMO_USERS.map((u) => (
                <option key={u.token} value={u.token}>
                  {u.name} · {u.company}
                </option>
              ))}
            </select>
          </label>
          <DateRangePicker value={range} onChange={setRange} />
          <label>
            Currency
            <select value={currency} onChange={(e) => setCurrency(e.target.value)}>
              {CURRENCIES.map((c) => (
                <option key={c} value={c}>
                  {c}
                </option>
              ))}
            </select>
          </label>
        </div>
      </header>

      <main className="content">
        {error && <div className="alert">{error}</div>}

        <div className="page-heading">
          <h1>{me ? me.account.name : 'Loading…'}</h1>
          {me && (
            <p className="muted">
              {me.account.industry} · {labelFor(range)} · Reporting in {currency}
            </p>
          )}
        </div>

        <KpiTiles summary={summary} />
        <PerformanceChart series={series} />

        <section className="panel">
          <h2>Recent transactions</h2>
          <Toolbar filters={filters} categories={categories} onChange={setFilters} />
          <TransactionsTable rows={rows} currency={me?.account.base_currency} />
        </section>
      </main>
    </div>
  )
}
