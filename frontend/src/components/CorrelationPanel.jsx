import { Scatter, ScatterChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'

function interpretation(value) {
  const strength = Math.abs(value)
  const direction = value < 0 ? 'inverse' : 'positive'
  if (strength >= 0.7) return `Strong ${direction} relationship`
  if (strength >= 0.4) return `Moderate ${direction} relationship`
  if (strength >= 0.2) return `Weak ${direction} relationship`
  return 'Little linear relationship'
}

export default function CorrelationPanel({ data, symbol }) {
  const score = data.at(-1)?.correlation_score
  return (
    <div className="panel rounded-2xl p-5">
      <div className="flex items-start justify-between">
        <div>
          <p className="text-xs font-semibold uppercase tracking-[0.16em] text-slate-500">Pearson correlation</p>
          <p className="mt-2 text-3xl font-semibold text-teal-300">{score == null ? '—' : Number(score).toFixed(3)}</p>
        </div>
        <span className="rounded-lg border border-teal-400/20 bg-teal-400/10 px-2.5 py-1 text-xs text-teal-300">{symbol}</span>
      </div>
      <p className="mt-2 text-xs text-slate-500">{score == null ? 'Awaiting correlation data' : interpretation(score)}</p>
      <div className="mt-4 h-36">
        <ResponsiveContainer width="100%" height="100%">
          <ScatterChart margin={{ top: 4, right: 4, bottom: -12, left: -20 }}>
            <XAxis type="number" dataKey="sentiment_avg" tick={{ fill: '#64748b', fontSize: 9 }} axisLine={false} tickLine={false} />
            <YAxis type="number" dataKey="market_change_pct" tick={{ fill: '#64748b', fontSize: 9 }} axisLine={false} tickLine={false} />
            <Tooltip cursor={{ strokeDasharray: '3 3' }} contentStyle={{ background: '#0b1916', border: '1px solid #243b36', borderRadius: 10 }} />
            <Scatter data={data} fill="#2dd4bf" />
          </ScatterChart>
        </ResponsiveContainer>
      </div>
    </div>
  )
}
