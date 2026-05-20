/** 匹配度进度条，颜色随分数变化 */
export default function MatchMeter({ score }) {
  // 颜色: <60 黄, 60-79 蓝, >=80 绿
  const color =
    score >= 80 ? 'var(--color-success)' :
    score >= 60 ? 'var(--color-accent)' :
    'var(--color-warning)'

  return (
    <div className="flex items-center gap-2">
      <div className="flex-1 h-2 rounded-full overflow-hidden" style={{ backgroundColor: 'var(--color-border)' }}>
        <div
          className="h-full rounded-full match-meter-fill"
          style={{ width: `${score}%`, backgroundColor: color }}
        />
      </div>
      <span className="text-xs font-bold min-w-[3rem] text-right" style={{ color }}>
        {score}%
      </span>
    </div>
  )
}
