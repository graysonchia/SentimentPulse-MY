import { useEffect, useMemo, useState } from 'react'
import { Activity, BarChart3, CircleDollarSign, Newspaper, RefreshCw, TrendingUp } from 'lucide-react'

import CorrelationPanel from '../components/CorrelationPanel'
import KPICard from '../components/KPICard'
import MarketOverlay from '../components/MarketOverlay'
import NewsTable from '../components/NewsTable'
import SentimentChart from '../components/SentimentChart'
import SourceFilter from '../components/SourceFilter'
import { getArticles, getCorrelation, getDashboardStats, getSentimentSummary } from '../services/api'

const number = (value, digits = 2) => value == null ? '—' : Number(value).toLocaleString(undefined, { maximumFractionDigits: digits })

export default function Dashboard() {
  const [stats, setStats] = useState({})
  const [summary, setSummary] = useState([])
  const [correlations, setCorrelations] = useState([])
  const [articles, setArticles] = useState({ items: [], page: 1, pages: 0 })
  const [source, setSource] = useState('All')
  const [symbol, setSymbol] = useState('KLCI')
  const [page, setPage] = useState(1)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const applyOverview = (statsData, summaryData, correlationData) => {
    setStats(statsData)
    setSummary(summaryData)
    setCorrelations(correlationData)
  }

  const loadOverview = async () => {
    setLoading(true)
    setError('')
    try {
      const [statsData, summaryData, correlationData] = await Promise.all([
        getDashboardStats(),
        getSentimentSummary(),
        getCorrelation(),
      ])
      applyOverview(statsData, summaryData, correlationData)
    } catch {
      setError('The API is unavailable. Start the FastAPI server and refresh.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    let active = true
    Promise.all([getDashboardStats(), getSentimentSummary(), getCorrelation()])
      .then(([statsData, summaryData, correlationData]) => {
        if (active) applyOverview(statsData, summaryData, correlationData)
      })
      .catch(() => {
        if (active) setError('The API is unavailable. Start the FastAPI server and refresh.')
      })
      .finally(() => {
        if (active) setLoading(false)
      })
    return () => { active = false }
  }, [])
  useEffect(() => {
    getArticles({ page, page_size: 10, days: 30, source: source === 'All' ? undefined : source })
      .then(setArticles)
      .catch(() => setError('Could not load the news feed.'))
  }, [source, page])

  const selectedCorrelation = useMemo(
    () => correlations.filter((row) => row.symbol === (symbol === 'KLCI' ? '^KLSE' : 'MYRUSD=X')),
    [correlations, symbol],
  )

  return (
    <main className="grid-glow min-h-screen">
      <div className="mx-auto max-w-[1500px] px-4 py-6 sm:px-6 lg:px-8">
        <header className="mb-7 flex flex-col justify-between gap-4 border-b border-white/[0.07] pb-6 sm:flex-row sm:items-center">
          <div className="flex items-center gap-3">
            <div className="rounded-xl bg-teal-400 p-2.5 text-slate-950"><Activity size={22} /></div>
            <div>
              <h1 className="text-xl font-bold tracking-tight text-slate-100">SentimentPulse <span className="text-teal-300">MY</span></h1>
              <p className="text-xs text-slate-500">Malaysian market intelligence</p>
            </div>
          </div>
          <button onClick={loadOverview} className="flex items-center gap-2 self-start rounded-lg border border-white/10 bg-white/[0.03] px-3 py-2 text-xs text-slate-400 hover:text-slate-100 sm:self-auto">
            <RefreshCw size={14} className={loading ? 'animate-spin' : ''} /> Refresh data
          </button>
        </header>

        {error && <div className="mb-5 rounded-xl border border-amber-400/20 bg-amber-400/10 px-4 py-3 text-sm text-amber-200">{error}</div>}

        <section className="grid gap-4 sm:grid-cols-2 xl:grid-cols-5">
          <KPICard title="Articles analyzed" value={number(stats.total_articles, 0)} detail="All indexed coverage" icon={Newspaper} />
          <KPICard title="Today's sentiment" value={number(stats.today_sentiment, 3)} detail={stats.today_sentiment_label || 'No data'} icon={Activity} tone="blue" />
          <KPICard title="KLCI close" value={number(stats.klci_close)} detail="FTSE Bursa Malaysia" icon={TrendingUp} tone="amber" />
          <KPICard title="MYR / USD" value={number(stats.myrusd_rate, 4)} detail="Latest market close" icon={CircleDollarSign} tone="violet" />
          <KPICard title="Correlation" value={number(stats.correlation_coefficient, 3)} detail="Sentiment → next day KLCI" icon={BarChart3} />
        </section>

        <section className="mt-5 grid gap-5 xl:grid-cols-[1.65fr_1fr]">
          <div className="panel rounded-2xl p-5">
            <div className="mb-3">
              <h2 className="font-semibold text-slate-100">Sentiment trend</h2>
              <p className="text-xs text-slate-500">Daily average model scores · last 30 days</p>
            </div>
            <SentimentChart data={summary} />
          </div>
          <CorrelationPanel data={selectedCorrelation} symbol={symbol} />
        </section>

        <section className="panel mt-5 rounded-2xl p-5">
          <div className="mb-3 flex flex-col justify-between gap-3 sm:flex-row sm:items-center">
            <div>
              <h2 className="font-semibold text-slate-100">Market vs sentiment</h2>
              <p className="text-xs text-slate-500">FinBERT signal compared with the following market session</p>
            </div>
            <div className="flex rounded-lg border border-white/10 bg-black/15 p-1">
              {['KLCI', 'MYRUSD'].map((item) => (
                <button key={item} onClick={() => setSymbol(item)} className={`rounded-md px-3 py-1.5 text-xs font-medium ${symbol === item ? 'bg-teal-400 text-slate-950' : 'text-slate-500'}`}>{item}</button>
              ))}
            </div>
          </div>
          <MarketOverlay data={selectedCorrelation} symbol={symbol} />
        </section>

        <section className="panel mt-5 overflow-hidden rounded-2xl">
          <div className="flex flex-col justify-between gap-4 border-b border-white/[0.07] px-5 py-4 sm:flex-row sm:items-center">
            <div>
              <h2 className="font-semibold text-slate-100">Malaysian financial news</h2>
              <p className="text-xs text-slate-500">VADER and FinBERT classifications side by side</p>
            </div>
            <SourceFilter value={source} onChange={(value) => { setSource(value); setPage(1) }} />
          </div>
          <NewsTable articles={articles.items} page={articles.page || page} pages={articles.pages} onPage={setPage} />
        </section>
      </div>
    </main>
  )
}
