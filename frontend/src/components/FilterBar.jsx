export default function FilterBar({ sortBy, onSortChange, filterLabel, onFilterChange }) {
  const baseSelectStyle = {
    backgroundColor: 'var(--color-bg-card)',
    border: '1px solid var(--color-border)',
    color: 'var(--color-text-primary)',
  }

  return (
    <div className="flex flex-wrap items-center gap-3">
      <select
        value={sortBy}
        onChange={(e) => onSortChange(e.target.value)}
        className="text-sm rounded-lg px-3 py-2 focus:outline-none focus:ring-2"
        style={baseSelectStyle}
      >
        <option value="match_score">按匹配度</option>
        <option value="qs_ranking">按 QS 排名</option>
        <option value="tuition">按学费 (低→高)</option>
        <option value="country">按国家</option>
      </select>

      <div className="flex gap-1">
        {['全部', '冲刺', '主申', '保底'].map((label) => (
          <button
            key={label}
            type="button"
            onClick={() => onFilterChange(label === '全部' ? null : label)}
            className={`text-xs px-3 py-1.5 rounded-full font-medium transition-colors ${
              filterLabel === label || (label === '全部' && !filterLabel)
                ? 'text-white'
                : ''
            }`}
            style={
              filterLabel === label || (label === '全部' && !filterLabel)
                ? { background: 'linear-gradient(135deg, #b8753e, #c8983e)' }
                : { color: 'var(--color-text-muted)', border: '1px solid var(--color-border)' }
            }
          >
            {label}
          </button>
        ))}
      </div>
    </div>
  )
}
