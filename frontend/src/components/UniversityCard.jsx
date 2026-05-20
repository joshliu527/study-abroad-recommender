/** 大学浏览卡片 — 在 BrowsePage 中使用 */
export default function UniversityCard({ university, rank, onClick }) {
  const tags = university.tags ? university.tags.split(',') : []

  return (
    <div
      onClick={onClick}
      className="browse-card rounded-2xl p-5"
      style={{
        backgroundColor: 'var(--color-bg-card)',
        border: '1px solid var(--color-border)',
        boxShadow: 'var(--shadow-card)',
      }}
    >
      {/* 顶部: 排名 + 国家标签 */}
      <div className="flex items-center gap-2 mb-3">
        {university.qs_ranking && (
          <span className="text-xs font-bold px-2 py-0.5 rounded-full"
            style={{ backgroundColor: 'var(--color-accent)', color: '#fff' }}>
            QS #{university.qs_ranking}
          </span>
        )}
        {university.usnews_ranking && (
          <span className="text-xs font-medium px-2 py-0.5 rounded-full"
            style={{ backgroundColor: 'var(--color-bg-primary)', color: 'var(--color-text-muted)', border: '1px solid var(--color-border)' }}>
            US #{university.usnews_ranking}
          </span>
        )}
        <span className="text-xs px-2 py-0.5 rounded-full ml-auto"
          style={{ backgroundColor: 'var(--color-bg-primary)', color: 'var(--color-text-muted)' }}>
          {university.country}
        </span>
      </div>

      {/* 大学名称 */}
      <h3 className="text-lg font-semibold mb-1 truncate" style={{ color: 'var(--color-text-primary)' }}>
        {university.name}
      </h3>
      {university.name_en && (
        <p className="text-sm mb-2 truncate" style={{ color: 'var(--color-text-muted)' }}>
          {university.name_en}
        </p>
      )}

      {/* 城市 + 类型 */}
      <p className="text-sm mb-3" style={{ color: 'var(--color-text-secondary)' }}>
        📍 {university.city} · {university.type === 'public' ? '公立' : '私立'}
      </p>

      {/* 描述 */}
      {university.description && (
        <p className="text-sm mb-3 line-clamp-2" style={{ color: 'var(--color-text-muted)' }}>
          {university.description}
        </p>
      )}

      {/* 特色标签 */}
      <div className="flex flex-wrap gap-1 mb-3">
        {tags.slice(0, 3).map(t => (
          <span key={t}
            className="text-xs px-2 py-0.5 rounded-full"
            style={{ backgroundColor: 'var(--color-bg-primary)', color: 'var(--color-text-secondary)' }}>
            {t}
          </span>
        ))}
      </div>

      {/* 底部: 学费 */}
      <div className="flex items-center justify-between pt-3"
        style={{ borderTop: '1px solid var(--color-border)' }}>
        <span className="text-sm font-semibold" style={{ color: 'var(--color-accent)' }}>
          {university.tuition_min != null
            ? `${university.tuition_min}-${university.tuition_max} 万/年`
            : '学费待定'}
        </span>
        <span className="text-xs" style={{ color: 'var(--color-text-muted)' }}>
          查看详情 →
        </span>
      </div>
    </div>
  )
}
