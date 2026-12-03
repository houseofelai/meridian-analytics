import { fireEvent, render, screen, waitFor } from '@testing-library/react'
import { afterEach, describe, expect, it, vi } from 'vitest'
import ExportButton from './ExportButton.jsx'

vi.mock('../api.js', () => ({ downloadTransactionsCsv: vi.fn() }))
const { downloadTransactionsCsv } = await import('../api.js')

const filters = { search: '', type: 'expense', category: '' }

describe('ExportButton', () => {
  afterEach(() => vi.clearAllMocks())

  it('downloads with the current filters', async () => {
    downloadTransactionsCsv.mockResolvedValue()
    render(<ExportButton token="t" accountId={1} filters={filters} />)
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV' }))
    await waitFor(() => expect(downloadTransactionsCsv).toHaveBeenCalledWith('t', 1, filters))
  })

  it('offers a retry when the export fails', async () => {
    downloadTransactionsCsv.mockRejectedValue(new Error('nope'))
    render(<ExportButton token="t" accountId={1} filters={filters} />)
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV' }))
    expect(await screen.findByRole('button', { name: 'Export failed, retry' })).toBeEnabled()
  })
})
