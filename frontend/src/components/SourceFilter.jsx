const filters = ['All', 'Reuters', 'The Edge', 'Bernama']

export default function SourceFilter({ value, onChange }) {
  return (
    <div className="flex flex-wrap gap-2">
      {filters.map((source) => (
        <button
          key={source}
          onClick={() => onChange(source)}
          className={`rounded-lg px-3 py-1.5 text-xs font-medium transition ${
            value === source
              ? 'bg-teal-400 text-slate-950'
              : 'border border-white/10 bg-white/[0.03] text-slate-400 hover:text-slate-100'
          }`}
        >
          {source}
        </button>
      ))}
    </div>
  )
}
