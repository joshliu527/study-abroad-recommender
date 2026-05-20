import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import UniversityCard from '../components/UniversityCard'

import API from '../config'

/** 大学浏览页 — 首页，可搜索/筛选/分页的大学列表 */
export default function BrowsePage() {
  const navigate = useNavigate()
  const [universities, setUniversities] = useState([])
  const [loading, setLoading] = useState(true)
  const [total, setTotal] = useState(0)
  const [page, setPage] = useState(1)
  const [totalPages, setTotalPages] = useState(1)

  // 筛选状态
  const [search, setSearch] = useState('')
  const [selectedCountry, setSelectedCountry] = useState('')
  const [selectedMajor, setSelectedMajor] = useState('')
  const [selectedRegion, setSelectedRegion] = useState('')
  const [rankingRange, setRankingRange] = useState('')
  const [sortBy, setSortBy] = useState('qs_ranking')

  // 国家列表
  const [countries, setCountries] = useState([])
  const [majors, setMajors] = useState([])

  useEffect(() => {
    fetch(`${API}/countries`).then(r => r.json()).then(setCountries).catch(() => {})
    fetch(`${API}/majors`).then(r => r.json()).then(setMajors).catch(() => {})
  }, [])

  // 获取大学数据
  useEffect(() => {
    setLoading(true)
    const params = new URLSearchParams()
    params.set('page', page)
    params.set('page_size', '20')
    params.set('sort', sortBy)
    if (search) params.set('search', search)
    if (selectedCountry) params.set('country', selectedCountry)
    if (selectedMajor) params.set('major', selectedMajor)
    if (selectedRegion) params.set('region', selectedRegion)
    if (rankingRange) {
      const [min, max] = rankingRange.split('-').map(Number)
      if (min) params.set('ranking_min', min)
      if (max) params.set('ranking_max', max)
    }

    fetch(`${API}/universities/browse?${params}`)
      .then(r => r.json())
      .then(data => {
        setUniversities(data.items || [])
        setTotal(data.total || 0)
        setTotalPages(data.total_pages || 1)
        setLoading(false)
      })
      .catch(() => setLoading(false))
  }, [page, search, selectedCountry, selectedMajor, selectedRegion, rankingRange, sortBy])

  const handleSearch = (e) => { e.preventDefault(); setPage(1) }

  const clearFilters = () => {
    setSearch(''); setSelectedCountry(''); setSelectedMajor('')
    setSelectedRegion(''); setRankingRange(''); setSortBy('qs_ranking')
    setPage(1)
  }

  return (
    <div className="max-w-7xl mx-auto px-4 pb-16">
      {/* 页面标题 */}
      <div className="text-center mt-10 mb-6">
        <h1 className="text-4xl md:text-5xl font-bold mb-3" style={{ color: 'var(--color-text-primary)' }}>
          探索世界名校
        </h1>
        <p className="text-lg" style={{ color: 'var(--color-text-muted)' }}>
          覆盖 {countries.length} 个国家/地区 · {total} 所大学 · 487 个研究生项目
        </p>
      </div>

      {/* 搜索栏 */}
      <form onSubmit={handleSearch} className="mb-5">
        <div className="flex gap-2 max-w-2xl mx-auto">
          <input
            type="text"
            value={search}
            onChange={e => { setSearch(e.target.value); setPage(1) }}
            placeholder="搜索大学名称、城市、国家..."
            className="flex-1 rounded-xl px-5 py-3 text-base border focus:outline-none focus:ring-2"
            style={{
              backgroundColor: 'var(--color-input-bg)',
              border: '1px solid var(--color-border-input)',
              color: 'var(--color-text-primary)',
              '--tw-ring-color': 'var(--color-accent)',
            }}
          />
          <button
            type="submit"
            className="px-6 py-3 rounded-xl text-white text-base font-medium transition-opacity hover:opacity-90"
            style={{ background: 'linear-gradient(135deg, #b8753e, #c8983e)' }}
          >
            搜索
          </button>
        </div>
      </form>

      {/* 热门标签 + 筛选 */}
      <div className="flex flex-wrap items-center gap-2 mb-6 max-w-2xl mx-auto justify-center">
        {/* 国家快捷标签 */}
        {countries.slice(0, 8).map(c => (
          <button
            key={c.country}
            onClick={() => { setSelectedCountry(selectedCountry === c.country ? '' : c.country); setPage(1) }}
            className="px-3 py-1.5 rounded-full text-sm font-medium transition-all"
            style={{
              backgroundColor: selectedCountry === c.country ? 'var(--color-accent)' : 'var(--color-bg-card)',
              color: selectedCountry === c.country ? '#fff' : 'var(--color-text-secondary)',
              border: '1px solid ' + (selectedCountry === c.country ? 'var(--color-accent)' : 'var(--color-border)'),
            }}
          >
            {c.country} ({c.count})
          </button>
        ))}
        {/* 展开更多筛选 */}
        <button
          onClick={() => document.getElementById('advancedFilters').classList.toggle('hidden')}
          className="px-3 py-1.5 rounded-full text-sm font-medium transition-colors"
          style={{ border: '1px solid var(--color-border)', color: 'var(--color-text-secondary)' }}
        >
          更多筛选 ▼
        </button>
        {(search || selectedCountry || selectedMajor || selectedRegion || rankingRange) && (
          <button
            onClick={clearFilters}
            className="px-3 py-1.5 rounded-full text-sm font-medium"
            style={{ color: 'var(--color-danger)' }}
          >
            清除全部
          </button>
        )}
      </div>

      {/* 高级筛选面板 */}
      <div id="advancedFilters" className="hidden max-w-2xl mx-auto mb-6 p-5 rounded-2xl"
        style={{ backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)' }}>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
          {/* 地区 */}
          <div>
            <label className="text-sm font-medium mb-1 block" style={{ color: 'var(--color-text-secondary)' }}>地区</label>
            <select value={selectedRegion} onChange={e => { setSelectedRegion(e.target.value); setPage(1) }}
              className="w-full rounded-lg px-3 py-2 text-sm border focus:outline-none focus:ring-1"
              style={{ backgroundColor: 'var(--color-input-bg)', border: '1px solid var(--color-border-input)', color: 'var(--color-text-primary)' }}>
              <option value="">全部</option>
              <option value="北美">北美</option>
              <option value="欧洲">欧洲</option>
              <option value="亚洲">亚洲</option>
              <option value="大洋洲">大洋洲</option>
            </select>
          </div>
          {/* 专业 */}
          <div>
            <label className="text-sm font-medium mb-1 block" style={{ color: 'var(--color-text-secondary)' }}>专业方向</label>
            <select value={selectedMajor} onChange={e => { setSelectedMajor(e.target.value); setPage(1) }}
              className="w-full rounded-lg px-3 py-2 text-sm border focus:outline-none focus:ring-1"
              style={{ backgroundColor: 'var(--color-input-bg)', border: '1px solid var(--color-border-input)', color: 'var(--color-text-primary)' }}>
              <option value="">全部</option>
              {majors.map(m => (
                <option key={m.major} value={m.major}>{m.major} ({m.count})</option>
              ))}
            </select>
          </div>
          {/* 排名段 */}
          <div>
            <label className="text-sm font-medium mb-1 block" style={{ color: 'var(--color-text-secondary)' }}>QS 排名</label>
            <select value={rankingRange} onChange={e => { setRankingRange(e.target.value); setPage(1) }}
              className="w-full rounded-lg px-3 py-2 text-sm border focus:outline-none focus:ring-1"
              style={{ backgroundColor: 'var(--color-input-bg)', border: '1px solid var(--color-border-input)', color: 'var(--color-text-primary)' }}>
              <option value="">不限</option>
              <option value="1-20">Top 20</option>
              <option value="1-50">Top 50</option>
              <option value="1-100">Top 100</option>
              <option value="50-150">50-150</option>
              <option value="100-200">100+</option>
            </select>
          </div>
          {/* 排序 */}
          <div>
            <label className="text-sm font-medium mb-1 block" style={{ color: 'var(--color-text-secondary)' }}>排序</label>
            <select value={sortBy} onChange={e => { setSortBy(e.target.value); setPage(1) }}
              className="w-full rounded-lg px-3 py-2 text-sm border focus:outline-none focus:ring-1"
              style={{ backgroundColor: 'var(--color-input-bg)', border: '1px solid var(--color-border-input)', color: 'var(--color-text-primary)' }}>
              <option value="qs_ranking">按 QS 排名</option>
              <option value="name">按名称</option>
              <option value="tuition">按学费</option>
              <option value="country">按国家</option>
            </select>
          </div>
        </div>
      </div>

      {/* 结果计数 */}
      <div className="text-sm mb-4" style={{ color: 'var(--color-text-muted)' }}>
        共 {total} 所大学
      </div>

      {/* 大学卡片网格 */}
      {loading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {Array.from({ length: 6 }).map((_, i) => (
            <div key={i} className="skeleton rounded-2xl h-48" />
          ))}
        </div>
      ) : universities.length === 0 ? (
        <div className="text-center py-16">
          <div className="text-5xl mb-4">🔍</div>
          <p className="text-lg font-medium" style={{ color: 'var(--color-text-primary)' }}>未找到匹配的大学</p>
          <p className="text-sm mt-1" style={{ color: 'var(--color-text-muted)' }}>试试调整筛选条件</p>
          <button onClick={clearFilters} className="mt-4 px-5 py-2 rounded-lg text-white text-sm font-medium"
            style={{ background: 'linear-gradient(135deg, #b8753e, #c8983e)' }}>
            清除筛选
          </button>
        </div>
      ) : (
        <>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {universities.map((uni, idx) => (
              <UniversityCard
                key={uni.id}
                university={uni}
                rank={idx + 1}
                onClick={() => navigate(`/university/${uni.id}`)}
              />
            ))}
          </div>

          {/* 分页 */}
          {totalPages > 1 && (
            <div className="flex justify-center gap-2 mt-8">
              <button
                onClick={() => setPage(p => Math.max(1, p - 1))}
                disabled={page === 1}
                className="px-4 py-2 rounded-lg text-sm font-medium disabled:opacity-40"
                style={{ border: '1px solid var(--color-border)', color: 'var(--color-text-secondary)' }}
              >
                上一页
              </button>
              {Array.from({ length: totalPages }, (_, i) => i + 1).map(p => (
                <button
                  key={p}
                  onClick={() => setPage(p)}
                  className="w-10 h-10 rounded-lg text-sm font-medium transition-colors"
                  style={{
                    backgroundColor: p === page ? 'var(--color-accent)' : 'var(--color-bg-card)',
                    color: p === page ? '#fff' : 'var(--color-text-secondary)',
                    border: p === page ? 'none' : '1px solid var(--color-border)',
                  }}
                >
                  {p}
                </button>
              ))}
              <button
                onClick={() => setPage(p => Math.min(totalPages, p + 1))}
                disabled={page === totalPages}
                className="px-4 py-2 rounded-lg text-sm font-medium disabled:opacity-40"
                style={{ border: '1px solid var(--color-border)', color: 'var(--color-text-secondary)' }}
              >
                下一页
              </button>
            </div>
          )}
        </>
      )}
    </div>
  )
}
