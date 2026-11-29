const API_URL = import.meta.env.VITE_API_URL ?? ''

async function request(path, token) {
  const response = await fetch(`${API_URL}${path}`, {
    headers: { Authorization: `Bearer ${token}` },
  })
  if (!response.ok) {
    throw new Error(`Request failed (${response.status}): ${path}`)
  }
  return response.json()
}

function query(params) {
  const search = new URLSearchParams()
  for (const [key, value] of Object.entries(params)) {
    if (value !== undefined && value !== null && value !== '') search.set(key, value)
  }
  const text = search.toString()
  return text ? `?${text}` : ''
}

export function fetchMe(token) {
  return request('/api/me', token)
}

export function fetchSummary(token, accountId, { currency }) {
  return request(`/api/accounts/${accountId}/summary${query({ currency })}`, token)
}

export function fetchTimeseries(token, accountId, { currency }) {
  return request(`/api/accounts/${accountId}/timeseries${query({ currency })}`, token)
}

export function fetchCategories(token, accountId) {
  return request(`/api/accounts/${accountId}/categories`, token)
}

export function fetchTransactions(token, accountId, filters) {
  const { type, category, search } = filters
  return request(
    `/api/accounts/${accountId}/transactions${query({ type, category, search })}`,
    token,
  )
}

export async function downloadTransactionsCsv(token, accountId, filters) {
  const { type, category, search } = filters
  const path = `/api/accounts/${accountId}/transactions/export.csv${query({ type, category, search })}`
  const response = await fetch(`${API_URL}${path}`, {
    headers: { Authorization: `Bearer ${token}` },
  })
  if (!response.ok) {
    throw new Error(`Export failed (${response.status})`)
  }

  const disposition = response.headers.get('Content-Disposition') ?? ''
  const filename = disposition.match(/filename="(.+)"/)?.[1] ?? 'transactions.csv'
  const url = URL.createObjectURL(await response.blob())
  const link = document.createElement('a')
  link.href = url
  link.download = filename
  link.click()
  URL.revokeObjectURL(url)
}
