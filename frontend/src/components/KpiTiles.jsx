import { formatMoney } from '../format.js'

export default function KpiTiles({ summary }) {
  if (!summary) return <div className="kpi-row kpi-row--loading" />

  const { currency, revenue, expenses, net_profit: netProfit, transaction_count: count } = summary

  return (
    <div className="kpi-row">
      <div className="kpi" title="Total revenue recieved in this period">
        <span className="kpi__label">Revenue</span>
        <span className="kpi__value">{formatMoney(revenue, currency)}</span>
      </div>
      <div className="kpi" title="Total expenses paid in this period">
        <span className="kpi__label">Expenses</span>
        <span className="kpi__value">{formatMoney(expenses, currency)}</span>
      </div>
      <div className="kpi" title="Revenue minus expenses">
        <span className="kpi__label">Net profit</span>
        <span className={`kpi__value${netProfit < 0 ? ' kpi__value--negative' : ''}`}>
          {formatMoney(netProfit, currency)}
        </span>
      </div>
      <div className="kpi">
        <span className="kpi__label">Transactions</span>
        <span className="kpi__value">{count.toLocaleString('en-GB')}</span>
      </div>
    </div>
  )
}
