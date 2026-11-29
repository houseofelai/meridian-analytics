import { describe, expect, it } from 'vitest'
import { formatDate, formatMoney, formatMonth } from './format.js'

describe('formatMoney', () => {
  it('formats currency with two decimals', () => {
    expect(formatMoney(1234.5, 'GBP')).toBe('£1,234.50')
  })

  it('supports compact notation for axes', () => {
    // ICU versions disagree on "M" vs "m", so only check the shape.
    expect(formatMoney(1_250_000, 'USD', { compact: true })).toMatch(/^US\$1\.3[mM]$/)
  })

  it('formats negative amounts', () => {
    expect(formatMoney(-42, 'EUR')).toBe('-€42.00')
  })
})

describe('dates', () => {
  it('formats ISO dates', () => {
    expect(formatDate('2026-03-07')).toBe('7 Mar 2026')
  })

  it('formats year-month buckets', () => {
    expect(formatMonth('2026-11')).toBe('Nov 26')
  })
})
