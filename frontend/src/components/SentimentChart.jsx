import {
  CartesianGrid,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'

const tooltipStyle = {
  background: '#0b1916',
  border: '1px solid rgba(148,163,184,.18)',
  borderRadius: 12,
  color: '#dce7e4',
}

export default function SentimentChart({ data }) {
  return (
    <ResponsiveContainer width="100%" height={310}>
      <LineChart data={data} margin={{ top: 12, right: 12, left: -18, bottom: 0 }}>
        <CartesianGrid stroke="rgba(148,163,184,.08)" vertical={false} />
        <XAxis dataKey="date" tick={{ fill: '#64748b', fontSize: 11 }} tickLine={false} axisLine={false} minTickGap={30} />
        <YAxis domain={[-1, 1]} tick={{ fill: '#64748b', fontSize: 11 }} tickLine={false} axisLine={false} />
        <Tooltip contentStyle={tooltipStyle} />
        <Legend wrapperStyle={{ fontSize: 12, paddingTop: 12 }} />
        <Line type="monotone" dataKey="vader_avg" name="VADER" stroke="#38bdf8" strokeWidth={2} dot={false} />
        <Line type="monotone" dataKey="finbert_avg" name="FinBERT" stroke="#2dd4bf" strokeWidth={2.5} dot={false} />
      </LineChart>
    </ResponsiveContainer>
  )
}
