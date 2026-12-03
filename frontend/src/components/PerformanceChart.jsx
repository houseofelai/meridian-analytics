import {
  Bar,
  CartesianGrid,
  ComposedChart,
  Legend,
  Line,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'
import { formatMoney, formatMonth } from '../format.js'

export default function PerformanceChart({ series }) {
  if (!series) return <div className="panel chart chart--loading" />

  const { currency, points } = series

  return (
    <section className="panel chart">
      <h2>Financial performance</h2>
      <ResponsiveContainer width="100%" height={300}>
        <ComposedChart data={points} margin={{ top: 8, right: 16, bottom: 0, left: 8 }}>
          <CartesianGrid stroke="#e6e9ef" vertical={false} />
          <XAxis dataKey="month" tickFormatter={formatMonth} tickLine={false} axisLine={false} />
          <YAxis
            tickFormatter={(v) => formatMoney(v, currency, { compact: true })}
            tickLine={false}
            axisLine={false}
            width={72}
          />
          <Tooltip
            formatter={(value) => formatMoney(value, currency)}
            labelFormatter={formatMonth}
          />
          <Legend iconType="circle" />
          <Bar dataKey="revenue" name="Revenue" fill="#2f6fde" radius={[3, 3, 0, 0]} />
          <Bar dataKey="expenses" name="Expenses" fill="#a9b8d4" radius={[3, 3, 0, 0]} />
          <Line dataKey="net_profit" name="Net profit" stroke="#0f9d74" strokeWidth={2} dot={false} />
        </ComposedChart>
      </ResponsiveContainer>
    </section>
  )
}
