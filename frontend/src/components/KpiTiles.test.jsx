import { render, screen } from '@testing-library/react'
import { describe, expect, it } from 'vitest'
import KpiTiles from './KpiTiles.jsx'

const summary = {
  currency: 'GBP',
  revenue: 120000,
  expenses: 80000,
  net_profit: 40000,
  transaction_count: 1532,
}

describe('KpiTiles', () => {
  it('renders the four headline figures', () => {
    render(<KpiTiles summary={summary} />)
    expect(screen.getByText('£120,000.00')).toBeInTheDocument()
    expect(screen.getByText('£80,000.00')).toBeInTheDocument()
    expect(screen.getByText('£40,000.00')).toBeInTheDocument()
    expect(screen.getByText('1,532')).toBeInTheDocument()
  })

  it('uses the same metric names as the rest of the dashboard', () => {
    render(<KpiTiles summary={summary} />)
    for (const label of ['Revenue', 'Expenses', 'Net profit', 'Transactions']) {
      expect(screen.getByText(label)).toBeInTheDocument()
    }
  })

  it('highlights a net loss', () => {
    render(<KpiTiles summary={{ ...summary, expenses: 150000, net_profit: -30000 }} />)
    expect(screen.getByText('-£30,000.00')).toHaveClass('kpi__value--negative')
  })

  it('renders a placeholder while loading', () => {
    const { container } = render(<KpiTiles summary={null} />)
    expect(container.querySelector('.kpi-row--loading')).toBeInTheDocument()
  })
})
