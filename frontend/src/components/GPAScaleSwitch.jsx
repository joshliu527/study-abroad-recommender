const SCALES = [
  { value: '4.0', label: '4.0 分制', placeholder: '例如 3.6' },
  { value: '5.0', label: '5.0 分制', placeholder: '例如 4.5' },
  { value: 'percentage', label: '百分制', placeholder: '例如 90' },
]

export default function GPAScaleSwitch({ scale, gpa, onScaleChange, onGpaChange }) {
  return (
    <div>
      {/* 制式切换按钮 */}
      <label className="block text-sm font-medium mb-1.5" style={{ color: 'var(--color-text-secondary)' }}>
        GPA 类型
      </label>
      <div className="flex gap-1 mb-2">
        {SCALES.map((s) => (
          <button
            key={s.value}
            type="button"
            onClick={() => onScaleChange(s.value)}
            className={`flex-1 py-2 px-3 text-sm rounded-lg font-medium transition-all ${
              scale === s.value
                ? 'text-white shadow-sm'
                : 'hover:bg-gray-100 dark:hover:bg-gray-800'
            }`}
            style={
              scale === s.value
                ? { background: 'linear-gradient(135deg, #b8753e, #c8983e)' }
                : { color: 'var(--color-text-muted)', border: '1px solid var(--color-border)' }
            }
          >
            {s.label}
          </button>
        ))}
      </div>
      {/* GPA 输入 */}
      <input
        type="number"
        step="0.01"
        min="0"
        max={scale === 'percentage' ? '100' : scale === '5.0' ? '5.0' : '4.0'}
        required
        value={gpa}
        onChange={(e) => onGpaChange(e.target.value)}
        placeholder={SCALES.find((s) => s.value === scale)?.placeholder}
        className="w-full rounded-lg px-4 py-2.5 text-sm transition-colors focus:outline-none focus:ring-2"
        style={{
          backgroundColor: 'var(--color-bg-card)',
          border: '1px solid var(--color-border)',
          color: 'var(--color-text-primary)',
        }}
      />
    </div>
  )
}
