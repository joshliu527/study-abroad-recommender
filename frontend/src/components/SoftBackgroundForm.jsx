const COMPETITION_LEVELS = ['无', '校级', '省级', '国家级/国际级']

export default function SoftBackgroundForm({ data, onChange }) {
  // data: { research_count, internship_count, papers_count, competition_level }
  const update = (field, value) => onChange({ ...data, [field]: value })

  const fields = [
    { label: '科研经历', name: 'research_count', max: 5, placeholder: '0' },
    { label: '实习经历', name: 'internship_count', max: 10, placeholder: '0' },
    { label: '发表论文', name: 'papers_count', max: 10, placeholder: '0' },
  ]

  return (
    <div className="space-y-3">
      <h3 className="text-sm font-semibold" style={{ color: 'var(--color-text-primary)' }}>
        软实力背景
      </h3>
      {/* 数量输入 */}
      <div className="grid grid-cols-3 gap-3">
        {fields.map((f) => (
          <div key={f.name}>
            <label className="block text-xs mb-1" style={{ color: 'var(--color-text-muted)' }}>
              {f.label}
            </label>
            <input
              type="number"
              min="0"
              max={f.max}
              value={data[f.name] || 0}
              onChange={(e) => update(f.name, parseInt(e.target.value) || 0)}
              placeholder={f.placeholder}
              className="w-full rounded-lg px-3 py-2 text-sm text-center transition-colors focus:outline-none focus:ring-2"
              style={{
                backgroundColor: 'var(--color-bg-card)',
                border: '1px solid var(--color-border)',
                color: 'var(--color-text-primary)',
              }}
            />
          </div>
        ))}
      </div>
      {/* 竞赛奖项 */}
      <div>
        <label className="block text-xs mb-1" style={{ color: 'var(--color-text-muted)' }}>
          竞赛最高奖项
        </label>
        <select
          value={data.competition_level || '无'}
          onChange={(e) => update('competition_level', e.target.value)}
          className="w-full rounded-lg px-3 py-2 text-sm transition-colors focus:outline-none focus:ring-2"
          style={{
            backgroundColor: 'var(--color-bg-card)',
            border: '1px solid var(--color-border)',
            color: 'var(--color-text-primary)',
          }}
        >
          {COMPETITION_LEVELS.map((lv) => (
            <option key={lv} value={lv}>{lv}</option>
          ))}
        </select>
      </div>
    </div>
  )
}
