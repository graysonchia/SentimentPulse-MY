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

export default function MarketOverlay({ data, symbol }) {
  return (
    <ResponsiveContainer width="100%" height={310}>
      <ComposedChart data={data} margin={{ top: 12, right: 4, left: -18 }}>
        <CartesianGrid stroke="rgba(148,163,184,.08)" vertical={false} />
        <XAxis dataKey="date" tick={{ fill: '#64748b', fontSize: 11 }} tickLine={false} axisLine={false} minTickGap={28} />
        <YAxis yAxisId="sentiment" domain={[-1, 1]} tick={{ fill: '#64748b', fontSize: 11 }} tickLine={false} axisLine={false} />
        <YAxis yAxisId="market" orientation="right" tick={{ fill: '#64748b', fontSize: 11 }} tickLine={false} axisLine={false} width={48} />
        <Tooltip contentStyle={{ background: '#0b1916', border: '1px solid #243b36', borderRadius: 12 }} />
        <Legend wrapperStyle={{ fontSize: 12, paddingTop: 12 }} />
        <Bar yAxisId="sentiment" dataKey="sentiment_avg" name="Sentiment" fill="#2dd4bf" opacity={0.38} radius={[3, 3, 0, 0]} />
        <Line yAxisId="market" type="monotone" dataKey="market_close" name={symbol} stroke="#fbbf24" strokeWidth={2.2} dot={false} />
      </ComposedChart>
    </ResponsiveContainer>
  )
}
