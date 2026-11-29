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

  it('renders a placeholder while loading', () => {
    const { container } = render(<KpiTiles summary={null} />)
    expect(container.querySelector('.kpi-row--loading')).toBeInTheDocument()
  })
})
