import { ArrowUpRight, ChevronLeft, ChevronRight } from 'lucide-react'

const badgeStyles = {
  positive: 'border-emerald-400/20 bg-emerald-400/10 text-emerald-300',
  negative: 'border-rose-400/20 bg-rose-400/10 text-rose-300',
  neutral: 'border-slate-400/20 bg-slate-400/10 text-slate-400',
}

function Badge({ value }) {
  return (
    <span className={`inline-flex rounded-full border px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide ${badgeStyles[value] || badgeStyles.neutral}`}>
      {value || 'pending'}
    </span>
  )
}

export default function NewsTable({ articles, page, pages, onPage }) {
  return (
    <>
      <div className="overflow-x-auto">
        <table className="w-full min-w-[820px] text-left">
          <thead>
            <tr className="border-b border-white/[0.07] text-[10px] uppercase tracking-[0.15em] text-slate-600">
              <th className="px-5 py-3 font-semibold">Article</th>
              <th className="px-3 py-3 font-semibold">Source</th>
              <th className="px-3 py-3 font-semibold">Published</th>
              <th className="px-3 py-3 font-semibold">VADER</th>
              <th className="px-3 py-3 font-semibold">FinBERT</th>
              <th className="px-5 py-3 text-right font-semibold">Score</th>
            </tr>
          </thead>
          <tbody>
            {articles.map((article) => (
              <tr key={article.id} className="border-b border-white/[0.045] text-sm transition hover:bg-white/[0.025]">
                <td className="max-w-xl px-5 py-4">
                  <a href={article.url} target="_blank" rel="noreferrer" className="group flex items-start gap-2 text-slate-200 hover:text-teal-300">
                    <span className="line-clamp-2">{article.title}</span>
                    <ArrowUpRight className="mt-0.5 shrink-0 opacity-0 transition group-hover:opacity-100" size={14} />
                  </a>
                </td>
                <td className="px-3 py-4 text-xs text-slate-400">{article.source}</td>
                <td className="px-3 py-4 text-xs text-slate-500">{new Date(article.published_at).toLocaleDateString()}</td>
                <td className="px-3 py-4"><Badge value={article.vader_label} /></td>
                <td className="px-3 py-4"><Badge value={article.finbert_label} /></td>
                <td className="px-5 py-4 text-right font-mono text-xs text-slate-300">
                  {article.finbert_score == null ? '—' : Number(article.finbert_score).toFixed(3)}
                </td>
              </tr>
            ))}
            {!articles.length && (
              <tr><td colSpan="6" className="px-5 py-14 text-center text-sm text-slate-500">No articles match this view.</td></tr>
            )}
          </tbody>
        </table>
      </div>
      <div className="flex items-center justify-between px-5 py-4 text-xs text-slate-500">
        <span>Page {page} of {pages || 1}</span>
        <div className="flex gap-2">
          <button disabled={page <= 1} onClick={() => onPage(page - 1)} className="rounded-lg border border-white/10 p-2 disabled:opacity-30"><ChevronLeft size={15} /></button>
          <button disabled={page >= pages} onClick={() => onPage(page + 1)} className="rounded-lg border border-white/10 p-2 disabled:opacity-30"><ChevronRight size={15} /></button>
        </div>
      </div>
    </>
  )
}
