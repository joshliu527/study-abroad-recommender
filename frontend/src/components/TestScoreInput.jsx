export default function TestScoreInput({ label, name, value, submitted, onChange, onToggle, placeholder }) {
  return (
    <div>
      <div className="flex items-center justify-between mb-1.5">
        <label className="text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>
          {label}
        </label>
        {/* 提交开关 */}
        <button
          type="button"
          onClick={onToggle}
          className={`relative inline-flex h-5 w-9 shrink-0 cursor-pointer rounded-full border-2 border-transparent transition-colors ${
            submitted ? '' : 'bg-gray-300 dark:bg-gray-600'
          }`}
          style={submitted ? { backgroundColor: 'var(--color-accent)' } : {}}
        >
          <span
            className={`inline-block h-4 w-4 rounded-full bg-white transition-transform ${
              submitted ? 'translate-x-4' : 'translate-x-0'
            }`}
          />
        </button>
      </div>
      <input
        type="number"
        name={name}
        value={value}
        onChange={(e) => onChange(e.target.name, e.target.value)}
        disabled={!submitted}
        placeholder={submitted ? placeholder : '未提交'}
        className="w-full rounded-lg px-4 py-2.5 text-sm transition-colors focus:outline-none focus:ring-2 disabled:opacity-40"
        style={{
          backgroundColor: 'var(--color-bg-card)',
          border: '1px solid var(--color-border)',
          color: 'var(--color-text-primary)',
        }}
      />
    </div>
  )
}
