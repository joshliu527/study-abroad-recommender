import { useState, useMemo } from 'react'
import { useLocation, useNavigate } from 'react-router-dom'
import MatchCard from '../components/MatchCard'
import FilterBar from '../components/FilterBar'
import CompareDrawer from '../components/CompareDrawer'
import ExportPDF from '../components/ExportPDF'

export default function ResultsPage() {
  const location = useLocation()
  const navigate = useNavigate()
  const { results = [], count = 0 } = location.state || {}

  const [sortBy, setSortBy] = useState('match_score')
  const [filterLabel, setFilterLabel] = useState(null)
  const [drawerOpen, setDrawerOpen] = useState(false)

  // 排序 + 过滤
  const processed = useMemo(() => {
    let list = [...results]
    if (filterLabel) {
      list = list.filter((r) => r.match_label === filterLabel)
    }
    list.sort((a, b) => {
      switch (sortBy) {
        case 'qs_ranking': return (a.qs_ranking || 999) - (b.qs_ranking || 999)
        case 'tuition': return (a.tuition_per_year || 999) - (b.tuition_per_year || 999)
        case 'country': return (a.country || '').localeCompare(b.country || '')
        default: return b.match_score - a.match_score
      }
    })
    return list
  }, [results, sortBy, filterLabel])

  // 无结果状态
  if (count === 0) {
    return (
      <div className="max-w-lg mx-auto mt-20 px-4 text-center">
        <div className="text-6xl mb-4">🔍</div>
        <h2 className="text-xl font-semibold mb-2" style={{ color: 'var(--color-text-primary)' }}>
          未找到匹配项目
        </h2>
        <p className="mb-6" style={{ color: 'var(--color-text-muted)' }}>
          没有找到匹配的项目，可以尝试调整条件（降低 GPA 要求、扩大国家范围等）。
        </p>
        <button
          onClick={() => navigate('/')}
          className="px-6 py-2.5 rounded-lg text-white text-sm font-medium transition-opacity hover:opacity-90"
          style={{ background: 'linear-gradient(135deg, #b8753e, #c8983e)' }}>
          返回修改条件
        </button>
      </div>
    )
  }

  return (
    <div className="max-w-3xl mx-auto mt-6 px-4 pb-8">
      {/* 顶栏 */}
      <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
        <div className="flex items-center gap-3">
          <button
            onClick={() => navigate('/')}
            className="text-sm font-medium hover:underline"
            style={{ color: 'var(--color-accent)' }}>
            ← 修改条件
          </button>
          <span className="text-sm" style={{ color: 'var(--color-text-muted)' }}>
            共 {count} 个结果
          </span>
        </div>
        <div className="flex items-center gap-2">
          <ExportPDF results={processed} />
          <button
            onClick={() => setDrawerOpen(true)}
            className="flex items-center gap-1 px-4 py-2 rounded-lg text-sm font-medium transition-colors hover:bg-gray-100 dark:hover:bg-gray-800"
            style={{ backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)', color: 'var(--color-text-primary)' }}>
            <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
              <path strokeLinecap="round" strokeLinejoin="round" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
            </svg>
            对比
          </button>
        </div>
      </div>

      {/* 筛选栏 */}
      <div className="mb-4">
        <FilterBar
          sortBy={sortBy} onSortChange={setSortBy}
          filterLabel={filterLabel} onFilterChange={setFilterLabel} />
      </div>

      {/* 结果卡片列表 */}
      <div className="space-y-4">
        {processed.map((item, i) => (
          <MatchCard key={item.program_id} item={item} rank={i + 1} />
        ))}
      </div>

      {/* 对比抽屉 */}
      <CompareDrawer open={drawerOpen} onClose={() => setDrawerOpen(false)} />

      {/* 底部返回 */}
      <div className="text-center mt-10">
        <button
          onClick={() => navigate('/')}
          className="px-6 py-2 rounded-lg text-sm transition-colors"
          style={{ border: '1px solid var(--color-border)', color: 'var(--color-text-secondary)' }}>
          返回修改条件
        </button>
      </div>
    </div>
  )
}
