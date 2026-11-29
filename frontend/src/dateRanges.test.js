import { describe, expect, it } from 'vitest'
import { labelFor, rangeFor } from './dateRanges.js'

const today = new Date(2026, 10, 29) // 29 Nov 2026

describe('rangeFor', () => {
  it('last 30 days', () => {
    expect(rangeFor('last30', today)).toEqual({ start: '2026-10-30', end: '2026-11-29' })
  })

  it('year to date', () => {
    expect(rangeFor('ytd', today)).toEqual({ start: '2026-01-01', end: '2026-11-29' })
  })

  it('trailing twelve months matches the API default', () => {
    expect(rangeFor('last12', today)).toEqual({ start: '2025-11-29', end: '2026-11-29' })
  })

  it('rejects unknown presets', () => {
    expect(() => rangeFor('forever', today)).toThrow()
  })
})

describe('labelFor', () => {
  it('returns the human label', () => {
    expect(labelFor('ytd')).toBe('Year to date')
  })
})
