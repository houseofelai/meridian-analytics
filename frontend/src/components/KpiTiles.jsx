import { formatMoney } from '../format.js'

export default function KpiTiles({ summary }) {
  if (!summary) return <div className="kpi-row kpi-row--loading" />

  const { currency, revenue, expenses, net_profit: netProfit, transaction_count: count } = summary

  return (
    <div className="kpi-row">
      <div className="kpi">
        <span className="kpi__label">Income</span>
        <span className="kpi__value">{formatMoney(revenue, currency)}</span>
      </div>
      <div className="kpi">
        <span className="kpi__label">Outgoings</span>
        <span className="kpi__value">{formatMoney(expenses, currency)}</span>
      </div>
      <div className="kpi">
        <span className="kpi__label">Net</span>
        <span className="kpi__value">{formatMoney(netProfit, currency)}</span>
      </div>
      <div className="kpi">
        <span className="kpi__label">Transactions</span>
        <span className="kpi__value">{count.toLocaleString('en-GB')}</span>
      </div>
    </div>
  )
}
