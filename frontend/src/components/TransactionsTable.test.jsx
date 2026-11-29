import { fireEvent, render, screen } from '@testing-library/react'
import { describe, expect, it, vi } from 'vitest'
import TransactionsTable from './TransactionsTable.jsx'

const row = (id) => ({
  id,
  date: '2026-11-20',
  description: `Invoice ${id}`,
  counterparty: 'Kestrel Foods',
  category: 'Sales',
  type: 'income',
  amount: 100,
})

describe('TransactionsTable pagination', () => {
  it('shows the visible range and total', () => {
    render(
      <TransactionsTable
        rows={[row(1), row(2)]}
        currency="GBP"
        page={2}
        pageSize={50}
        total={120}
        onPageChange={() => {}}
      />,
    )
    expect(screen.getByText('Showing 51–100 of 120')).toBeInTheDocument()
    expect(screen.getByText('Page 2 of 3')).toBeInTheDocument()
  })

  it('moves between pages', () => {
    const onPageChange = vi.fn()
    render(
      <TransactionsTable
        rows={[row(1)]}
        currency="GBP"
        page={1}
        pageSize={50}
        total={120}
        onPageChange={onPageChange}
      />,
    )
    expect(screen.getByRole('button', { name: 'Previous' })).toBeDisabled()
    fireEvent.click(screen.getByRole('button', { name: 'Next' }))
    expect(onPageChange).toHaveBeenCalledWith(2)
  })
})
