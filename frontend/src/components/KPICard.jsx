const tones = {
  teal: 'from-teal-400/20 to-teal-400/0 text-teal-300',
  amber: 'from-amber-400/20 to-amber-400/0 text-amber-300',
  blue: 'from-sky-400/20 to-sky-400/0 text-sky-300',
  violet: 'from-violet-400/20 to-violet-400/0 text-violet-300',
}

export default function KPICard({ title, value, detail, icon: Icon, tone = 'teal' }) {
  return (
    <div className="panel relative overflow-hidden rounded-2xl p-5">
      <div className={`absolute inset-x-0 top-0 h-20 bg-gradient-to-b ${tones[tone]}`} />
      <div className="relative flex items-start justify-between gap-4">
        <div>
          <p className="text-xs font-semibold uppercase tracking-[0.16em] text-slate-500">{title}</p>
          <p className="mt-3 text-2xl font-semibold tracking-tight text-slate-100">{value}</p>
          <p className="mt-2 text-xs text-slate-500">{detail}</p>
        </div>
        <div className={`rounded-xl border border-white/5 bg-black/15 p-2.5 ${tones[tone].split(' ').at(-1)}`}>
          <Icon size={19} strokeWidth={1.8} />
        </div>
      </div>
    </div>
  )
}
