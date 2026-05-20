import { useState } from 'react'
import { useCompare } from '../contexts/CompareContext'
import MatchMeter from './MatchMeter'

/** 匹配结果卡片，可展开查看详情 */
export default function MatchCard({ item, rank }) {
  const [expanded, setExpanded] = useState(false)
  const { addToCompare, removeFromCompare, isInCompare } = useCompare()
  const inCompare = isInCompare(item.program_id)

  const labelColors = {
    '冲刺': { bg: '#fef2f2', text: '#dc2626', darkBg: 'rgba(220,38,38,0.15)' },
    '主申': { bg: '#fff7ed', text: '#c2410c', darkBg: 'rgba(194,65,12,0.15)' },
    '保底': { bg: '#f0fdf4', text: '#16a34a', darkBg: 'rgba(22,163,74,0.15)' },
  }
  const lc = labelColors[item.match_label] || labelColors['主申']

  const handleCompare = () => {
    if (inCompare) {
      removeFromCompare(item.program_id)
    } else {
      addToCompare(item)
    }
  }

  return (
    <div
      className="card-transition rounded-2xl overflow-hidden cursor-pointer"
      style={{
        backgroundColor: 'var(--color-bg-card)',
        border: '1px solid var(--color-border)',
        boxShadow: 'var(--shadow-card)',
      }}
      onClick={() => setExpanded(!expanded)}
    >
      {/* 卡片头部 */}
      <div className="p-5">
        <div className="flex items-start justify-between mb-2">
          <div className="flex-1 min-w-0">
            <div className="flex items-center gap-2 mb-1">
              <span className="text-xs font-bold px-2 py-0.5 rounded-full"
                style={{ backgroundColor: lc.bg || lc.darkBg, color: lc.text }}>
                {item.match_label}
              </span>
              <span className="text-xs font-medium px-2 py-0.5 rounded-full"
                style={{ backgroundColor: 'var(--color-bg-primary)', color: 'var(--color-accent)' }}>
                #{rank} 推荐
              </span>
            </div>
            <h3 className="font-semibold text-base truncate" style={{ color: 'var(--color-text-primary)' }}>
              {item.university_name}
            </h3>
            <p className="text-sm truncate" style={{ color: 'var(--color-text-secondary)' }}>
              {item.program_name} · {item.degree_level}
            </p>
          </div>
          {/* 对比按钮 */}
          <button
            type="button"
            onClick={(e) => { e.stopPropagation(); handleCompare() }}
            className={`ml-2 p-2 rounded-lg text-xs font-medium transition-colors shrink-0 ${
              inCompare ? 'bg-red-50 text-red-600 dark:bg-red-900/20 dark:text-red-400' :
              'hover:bg-gray-100 dark:hover:bg-gray-800'
            }`}
            style={!inCompare ? { color: 'var(--color-text-muted)' } : {}}
            title={inCompare ? '移除对比' : '加入对比'}
          >
            {inCompare ? '已选' : '+对比'}
          </button>
        </div>

        {/* 排名 + 匹配度 */}
        <div className="flex items-center gap-4 text-xs mb-2" style={{ color: 'var(--color-text-muted)' }}>
          <span>QS #{item.qs_ranking || '-'}</span>
          <span>US News #{item.usnews_ranking || '-'}</span>
          <span>{item.country} · {item.city || ''}</span>
        </div>

        <MatchMeter score={item.match_score} />

        {/* 关键指标 */}
        <div className="grid grid-cols-4 gap-2 mt-3 text-xs">
          <div className="text-center p-2 rounded-lg" style={{ backgroundColor: 'var(--color-bg-primary)' }}>
            <div style={{ color: 'var(--color-text-muted)' }}>GPA 要求</div>
            <div className="font-semibold" style={{ color: 'var(--color-text-primary)' }}>
              {item.min_gpa}
              {item.gpa_surplus > 0 && <span className="text-green-600 ml-0.5">+{item.gpa_surplus}</span>}
            </div>
          </div>
          <div className="text-center p-2 rounded-lg" style={{ backgroundColor: 'var(--color-bg-primary)' }}>
            <div style={{ color: 'var(--color-text-muted)' }}>语言要求</div>
            <div className="font-semibold" style={{ color: 'var(--color-text-primary)' }}>
              {item.min_toefl ? `托福 ${item.min_toefl}` : ''}
              {item.min_ielts ? `雅思 ${item.min_ielts}` : ''}
              {!item.min_toefl && !item.min_ielts ? '-' : ''}
            </div>
          </div>
          <div className="text-center p-2 rounded-lg" style={{ backgroundColor: 'var(--color-bg-primary)' }}>
            <div style={{ color: 'var(--color-text-muted)' }}>录取率</div>
            <div className="font-semibold" style={{ color: 'var(--color-text-primary)' }}>
              {item.acceptance_rate != null ? `${(item.acceptance_rate * 100).toFixed(0)}%` : '-'}
            </div>
          </div>
          <div className="text-center p-2 rounded-lg" style={{ backgroundColor: 'var(--color-bg-primary)' }}>
            <div style={{ color: 'var(--color-text-muted)' }}>学费/年</div>
            <div className="font-semibold" style={{ color: 'var(--color-text-primary)' }}>
              {item.tuition_per_year ? `${item.tuition_per_year} 万` : '-'}
            </div>
          </div>
        </div>

        {/* 展开/收起箭头 */}
        <div className="text-center mt-2">
          <span className="text-xs" style={{ color: 'var(--color-text-muted)' }}>
            {expanded ? '收起详情 ↑' : '展开详情 ↓'}
          </span>
        </div>
      </div>

      {/* 展开面板 */}
      <div className={`collapse-enter ${expanded ? 'open' : ''}`}>
        <div
          className="px-5 pb-5 space-y-2 text-sm"
          style={{ borderTop: '1px solid var(--color-border)' }}
        >
          <div className="pt-4 grid grid-cols-2 gap-x-4 gap-y-2">
            <DetailRow label="录取平均 GPA" value={item.avg_admitted_gpa} />
            <DetailRow label="录取平均 TOEFL" value={item.avg_admitted_toefl} />
            <DetailRow label="录取平均 IELTS" value={item.avg_admitted_ielts} />
            <DetailRow label="录取平均 GRE" value={item.avg_admitted_gre} suffix={item.require_gre ? '' : '不要求'} />
            <DetailRow label="GMAT" value={item.require_gmat ? (item.min_gmat ? `≥${item.min_gmat}` : '要求') : '不要求'} />
            <DetailRow label="院校要求" value={item.school_tier_requirement} />
            <DetailRow label="学制" value={item.duration_years ? `${item.duration_years} 年` : null} />
            <DetailRow label="总费用" value={item.total_tuition ? `${item.total_tuition} 万` : null} />
            <DetailRow label="截止日期" value={item.application_deadline} />
          </div>

          {/* 奖学金 */}
          {item.scholarship_info && (
            <div className="pt-2">
              <span className="text-xs font-medium" style={{ color: 'var(--color-text-muted)' }}>奖学金机会：</span>
              <p className="text-xs mt-0.5" style={{ color: 'var(--color-text-secondary)' }}>{item.scholarship_info}</p>
            </div>
          )}

          {/* 评分细分 */}
          {item.score_breakdown && (
            <div className="pt-2">
              <span className="text-xs font-medium" style={{ color: 'var(--color-text-muted)' }}>评分细分：</span>
              <div className="grid grid-cols-4 gap-1 mt-1 text-xs">
                {Object.entries(item.score_breakdown).map(([k, v]) => (
                  <div key={k} className="text-center p-1 rounded" style={{ backgroundColor: 'var(--color-bg-primary)' }}>
                    <div style={{ color: 'var(--color-text-muted)' }}>{scoreLabel(k)}</div>
                    <div className="font-semibold" style={{ color: 'var(--color-text-primary)' }}>{v}</div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

function DetailRow({ label, value, suffix }) {
  return (
    <div className="flex justify-between">
      <span style={{ color: 'var(--color-text-muted)' }}>{label}</span>
      <span className="font-medium" style={{ color: 'var(--color-text-primary)' }}>
        {value != null ? value : '-'}{suffix ? ` ${suffix}` : ''}
      </span>
    </div>
  )
}

function scoreLabel(key) {
  const map = {
    gpa: 'GPA', school_tier: '院校', language: '语言',
    exam: '考试', soft_background: '软实力', budget: '预算', major: '专业',
  }
  return map[key] || key
}
