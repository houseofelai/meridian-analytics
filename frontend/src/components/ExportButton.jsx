import { useState } from 'react'
import { downloadTransactionsCsv } from '../api.js'

export default function ExportButton({ token, accountId, filters }) {
  const [busy, setBusy] = useState(false)
  const [failed, setFailed] = useState(false)

  const handleClick = async () => {
    setBusy(true)
    setFailed(false)
    try {
      await downloadTransactionsCsv(token, accountId, filters)
    } catch {
      setFailed(true)
    } finally {
      setBusy(false)
    }
  }

  return (
    <button
      type="button"
      className="button button--secondary"
      onClick={handleClick}
      disabled={busy || !accountId}
    >
      {busy ? 'Exporting…' : failed ? 'Export failed, retry' : 'Export CSV'}
    </button>
  )
}
