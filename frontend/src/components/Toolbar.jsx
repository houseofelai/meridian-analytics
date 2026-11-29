export default function Toolbar({ filters, categories, onChange }) {
  const update = (key) => (event) => onChange({ ...filters, [key]: event.target.value })

  return (
    <div className="toolbar">
      <input
        type="search"
        placeholder="Search description or counterparty"
        value={filters.search}
        onChange={update('search')}
        aria-label="Search transactions"
      />
      <select value={filters.type} onChange={update('type')} aria-label="Transaction type">
        <option value="">All types</option>
        <option value="income">Income</option>
        <option value="expense">Expense</option>
      </select>
      <select value={filters.category} onChange={update('category')} aria-label="Category">
        <option value="">All categories</option>
        {categories.map((c) => (
          <option key={c} value={c}>
            {c}
          </option>
        ))}
      </select>
    </div>
  )
}
