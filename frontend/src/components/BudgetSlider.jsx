export default function BudgetSlider({ value, onChange }) {
  const displayValue = value || 5

  return (
    <div>
      <label className="block text-sm font-medium mb-1.5" style={{ color: 'var(--color-text-secondary)' }}>
        年度预算（万元人民币/年）
      </label>
      <div className="flex items-center gap-3 mb-2">
        <input
          type="range"
          min="5"
          max="100"
          step="1"
          value={displayValue}
          onChange={(e) => onChange(parseInt(e.target.value))}
          className="w-full h-2 rounded-full appearance-none cursor-pointer"
          style={{ accentColor: 'var(--color-accent)' }}
        />
        <span className="text-lg font-bold min-w-[4rem] text-right" style={{ color: 'var(--color-accent)' }}>
          {displayValue} 万
        </span>
      </div>
      <div className="flex justify-between text-xs" style={{ color: 'var(--color-text-muted)' }}>
        <span>5 万</span>
        <span>100 万</span>
      </div>
    </div>
  )
}
