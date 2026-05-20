import { useNavigate } from 'react-router-dom'
import { useCompare } from '../contexts/CompareContext'
import MatchMeter from '../components/MatchMeter'

/** 对比页面 — 并排展示选中项目 */
export default function ComparePage() {
  const navigate = useNavigate()
  const { compareList, removeFromCompare, clearCompare } = useCompare()

  if (compareList.length === 0) {
    return (
      <div className="max-w-lg mx-auto mt-20 px-4 text-center">
        <div className="text-6xl mb-4">📋</div>
        <h2 className="text-xl font-semibold mb-2" style={{ color: 'var(--color-text-primary)' }}>
          对比列表为空
        </h2>
        <p className="mb-6" style={{ color: 'var(--color-text-muted)' }}>
          请在结果页面点击卡片上的「+对比」按钮添加项目。
        </p>
        <button
          onClick={() => navigate('/results')}
          className="px-6 py-2.5 rounded-lg text-white text-sm font-medium"
          style={{ background: 'linear-gradient(135deg, #b8753e, #c8983e)' }}>
          返回结果页
        </button>
      </div>
    )
  }

  // 对比维度定义
  const rows = [
    { label: '匹配度', key: 'match_score', render: (v, item) => <MatchMeter score={v} /> },
    { label: '匹配标签', key: 'match_label', render: (v) => (
      <span className={`text-xs font-bold px-2 py-0.5 rounded-full ${
        v === '冲刺' ? 'text-red-600 bg-red-50 dark:bg-red-900/20' :
        v === '主申' ? 'text-orange-700 bg-orange-50 dark:bg-orange-900/20' :
        'text-green-600 bg-green-50 dark:bg-green-900/20'
      }`}>{v}</span>
    )},
    { label: 'QS 排名', key: 'qs_ranking' },
    { label: 'US News', key: 'usnews_ranking' },
    { label: '国家', key: 'country' },
    { label: '城市', key: 'city' },
    { label: '最低 GPA', key: 'min_gpa' },
    { label: '录取均 GPA', key: 'avg_admitted_gpa' },
    { label: '录取均 IELTS', key: 'avg_admitted_ielts' },
    { label: '录取率', key: 'acceptance_rate', render: (v) => v != null ? `${(v * 100).toFixed(0)}%` : '-' },
    { label: '语言要求', key: '_lang', render: (_, item) => (
      <span>{item.min_toefl ? `托福 ${item.min_toefl}` : ''}{item.min_ielts ? ` / 雅思 ${item.min_ielts}` : ''}</span>
    )},
    { label: 'GRE', key: '_gre', render: (_, item) => (
      <span>{item.require_gre ? `≥${item.min_gre || '-'}` : '不要求'}</span>
    )},
    { label: 'GMAT', key: '_gmat', render: (_, item) => (
      <span>{item.require_gmat ? `≥${item.min_gmat || '-'}` : '不要求'}</span>
    )},
    { label: '院校要求', key: 'school_tier_requirement' },
    { label: '学费/年', key: 'tuition_per_year', render: (v) => v ? `${v} 万` : '-' },
    { label: '总费用', key: 'total_tuition', render: (v) => v ? `${v} 万` : '-' },
    { label: '学制', key: 'duration_years', render: (v) => v ? `${v} 年` : '-' },
    { label: '截止日期', key: 'application_deadline' },
  ]

  return (
    <div className="max-w-7xl mx-auto mt-8 px-4 pb-16">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold" style={{ color: 'var(--color-text-primary)' }}>
          项目对比
        </h1>
        <div className="flex gap-2">
          <button onClick={clearCompare}
            className="px-4 py-2 rounded-lg text-sm transition-colors"
            style={{ border: '1px solid var(--color-border)', color: 'var(--color-text-secondary)' }}>
            清空
          </button>
          <button onClick={() => navigate('/results')}
            className="px-4 py-2 rounded-lg text-sm transition-colors"
            style={{ border: '1px solid var(--color-border)', color: 'var(--color-text-secondary)' }}>
            返回结果
          </button>
        </div>
      </div>

      {/* 横向滚动对比表 */}
      <div className="overflow-x-auto">
        <table className="w-full min-w-[600px] text-sm border-collapse">
          <thead>
            <tr>
              <th
                className="text-left p-3 font-medium sticky left-0 z-10 min-w-[100px]"
                style={{ backgroundColor: 'var(--color-bg-primary)', color: 'var(--color-text-muted)' }}>
                对比维度
              </th>
              {compareList.map((item) => (
                <th key={item.program_id} className="p-3 min-w-[180px]" style={{ color: 'var(--color-text-primary)' }}>
                  <div className="font-semibold text-sm">{item.university_name}</div>
                  <div className="text-xs font-normal mt-0.5" style={{ color: 'var(--color-text-muted)' }}>
                    {item.program_name}
                  </div>
                  <button
                    onClick={() => removeFromCompare(item.program_id)}
                    className="mt-1 text-xs text-red-500 hover:text-red-700">
                    移除
                  </button>
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {rows.map((row, ri) => (
              <tr key={row.label}
                className="border-t"
                style={{ borderColor: 'var(--color-border)' }}>
                <td
                  className="p-3 sticky left-0 z-10 font-medium"
                  style={{
                    backgroundColor: ri % 2 === 0 ? 'var(--color-bg-primary)' : 'var(--color-bg-card)',
                    color: 'var(--color-text-secondary)',
                  }}>
                  {row.label}
                </td>
                {compareList.map((item) => (
                  <td
                    key={item.program_id}
                    className="p-3 text-center"
                    style={{
                      backgroundColor: ri % 2 === 0 ? 'var(--color-bg-primary)' : 'var(--color-bg-card)',
                      color: 'var(--color-text-primary)',
                    }}>
                    {row.render
                      ? row.render(item[row.key], item)
                      : (item[row.key] != null ? String(item[row.key]) : '-')}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
