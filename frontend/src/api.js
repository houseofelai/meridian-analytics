const API_URL = import.meta.env.VITE_API_URL ?? ''

export const PAGE_SIZE = 50

async function requestRaw(path, token) {
  const response = await fetch(`${API_URL}${path}`, {
    headers: { Authorization: `Bearer ${token}` },
  })
  if (!response.ok) {
    throw new Error(`Request failed (${response.status}): ${path}`)
  }
  return response
}

async function request(path, token) {
  return (await requestRaw(path, token)).json()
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

export async function fetchTransactions(token, accountId, filters, { page = 1 } = {}) {
  const { type, category, search } = filters
  const params = { type, category, search, page, page_size: PAGE_SIZE }
  const response = await requestRaw(
    `/api/accounts/${accountId}/transactions${query(params)}`,
    token,
  )
  return { rows: await response.json(), total: Number(response.headers.get('X-Total-Count') ?? 0) }
}
