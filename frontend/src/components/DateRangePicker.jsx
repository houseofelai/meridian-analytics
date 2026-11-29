import { RANGE_PRESETS } from '../dateRanges.js'

export default function DateRangePicker({ value, onChange }) {
  return (
    <label>
      Period
      <select value={value} onChange={(e) => onChange(e.target.value)}>
        {RANGE_PRESETS.map((preset) => (
          <option key={preset.id} value={preset.id}>
            {preset.label}
          </option>
        ))}
      </select>
    </label>
  )
}
