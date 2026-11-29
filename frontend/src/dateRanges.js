// Preset reporting periods for the dashboard. All ranges are inclusive and end today.

export const RANGE_PRESETS = [
  { id: 'last30', label: 'Last 30 days' },
  { id: 'last90', label: 'Last 90 days' },
  { id: 'thisQuarter', label: 'This quarter' },
  { id: 'ytd', label: 'Year to date' },
  { id: 'last12', label: 'Trailing 12 months' },
]

export const DEFAULT_RANGE = 'last12'

function iso(date) {
  const y = date.getFullYear()
  const m = String(date.getMonth() + 1).padStart(2, '0')
  const d = String(date.getDate()).padStart(2, '0')
  return `${y}-${m}-${d}`
}

function daysAgo(today, days) {
  const date = new Date(today)
  date.setDate(date.getDate() - days)
  return date
}

export function rangeFor(presetId, today = new Date()) {
  const year = today.getFullYear()
  const month = today.getMonth()
  let start

  switch (presetId) {
    case 'last30':
      start = daysAgo(today, 30)
      break
    case 'last90':
      start = daysAgo(today, 90)
      break
    case 'thisQuarter':
      start = new Date(year, Math.floor(month / 3) * 3 + 1, 1)
      break
    case 'ytd':
      start = new Date(year, 0, 1)
      break
    case 'last12':
      start = daysAgo(today, 365)
      break
    default:
      throw new Error(`Unknown range preset: ${presetId}`)
  }

  return { start: iso(start), end: iso(today) }
}

export function labelFor(presetId) {
  return RANGE_PRESETS.find((p) => p.id === presetId)?.label ?? presetId
}
