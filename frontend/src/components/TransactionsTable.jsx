import { formatDate, formatMoney } from '../format.js'

export default function TransactionsTable({ rows, currency }) {
  if (!rows) return <p className="muted">Loading transactions…</p>
  if (rows.length === 0) return <p className="muted">No transactions match these filters.</p>

  return (
    <div className="table-wrap">
      <table className="transactions">
        <thead>
          <tr>
            <th>Date</th>
            <th>Description</th>
            <th>Counterparty</th>
            <th>Category</th>
            <th className="num">Amount</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={row.id}>
              <td>{formatDate(row.date)}</td>
              <td>{row.description}</td>
              <td>{row.counterparty}</td>
              <td>
                <span className="tag">{row.category}</span>
              </td>
              <td className={`num ${row.type === 'expense' ? 'neg' : 'pos'}`}>
                {row.type === 'expense' ? '−' : '+'}
                {formatMoney(row.amount, currency)}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
