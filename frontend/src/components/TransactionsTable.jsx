import { formatDate, formatMoney } from '../format.js'

export default function TransactionsTable({ rows, currency, page, pageSize, total, onPageChange }) {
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
      <Pager page={page} pageSize={pageSize} total={total} onPageChange={onPageChange} />
    </div>
  )
}

function Pager({ page, pageSize, total, onPageChange }) {
  const lastPage = Math.max(1, Math.ceil(total / pageSize))
  const first = (page - 1) * pageSize + 1
  const last = Math.min(page * pageSize, total)

  return (
    <div className="pager">
      <span className="muted">
        Showing {first.toLocaleString('en-GB')}–{last.toLocaleString('en-GB')} of{' '}
        {total.toLocaleString('en-GB')}
      </span>
      <div className="pager__buttons">
        <button type="button" onClick={() => onPageChange(page - 1)} disabled={page <= 1}>
          Previous
        </button>
        <span>
          Page {page} of {lastPage}
        </span>
        <button type="button" onClick={() => onPageChange(page + 1)} disabled={page >= lastPage}>
          Next
        </button>
      </div>
    </div>
  )
}
