import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'

import API from '../config'

/** 大学详情页 — 学校信息 + 项目列表 */
export default function UniversityDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [uni, setUni] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetch(`${API}/universities/${id}`)
      .then(r => r.json())
      .then(data => { setUni(data); setLoading(false) })
      .catch(() => { setLoading(false) })
  }, [id])

  if (loading) {
    return (
      <div className="max-w-4xl mx-auto px-4 mt-12 pb-16">
        <div className="skeleton rounded-2xl h-64 mb-4" />
        <div className="skeleton rounded-2xl h-48 mb-4" />
      </div>
    )
  }

  if (!uni || uni.error) {
    return (
      <div className="max-w-lg mx-auto mt-20 px-4 text-center">
        <div className="text-6xl mb-4">🏫</div>
        <h2 className="text-xl font-semibold mb-2" style={{ color: 'var(--color-text-primary)' }}>大学未找到</h2>
        <button onClick={() => navigate('/')}
          className="px-6 py-2.5 rounded-lg text-white text-base font-medium mt-4"
          style={{ background: 'linear-gradient(135deg, #b8753e, #c8983e)' }}>
          返回浏览
        </button>
      </div>
    )
  }

  const tags = uni.tags ? uni.tags.split(',') : []

  return (
    <div className="max-w-5xl mx-auto px-4 pb-16">
      {/* 面包屑 */}
      <div className="mt-6 mb-4 text-sm" style={{ color: 'var(--color-text-muted)' }}>
        <button onClick={() => navigate('/')} className="hover:underline">大学浏览</button>
        <span className="mx-2">›</span>
        <span style={{ color: 'var(--color-text-secondary)' }}>{uni.name}</span>
      </div>

      {/* 学校信息横幅 */}
      <div className="rounded-2xl p-6 md:p-8 mb-6"
        style={{ backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)', boxShadow: 'var(--shadow-card)' }}>
        <div className="flex flex-wrap items-start gap-3 mb-3">
          {uni.qs_ranking && (
            <span className="text-sm font-bold px-3 py-1 rounded-full text-white"
              style={{ background: 'linear-gradient(135deg, #b8753e, #c8983e)' }}>
              QS #{uni.qs_ranking}
            </span>
          )}
          {uni.usnews_ranking && (
            <span className="text-sm font-medium px-3 py-1 rounded-full"
              style={{ backgroundColor: 'var(--color-bg-primary)', color: 'var(--color-text-muted)', border: '1px solid var(--color-border)' }}>
              US News #{uni.usnews_ranking}
            </span>
          )}
          <span className="text-sm px-3 py-1 rounded-full"
            style={{ backgroundColor: 'var(--color-bg-primary)', color: 'var(--color-text-secondary)' }}>
            {uni.country} · {uni.city}
          </span>
          <span className="text-sm px-3 py-1 rounded-full"
            style={{ backgroundColor: 'var(--color-bg-primary)', color: 'var(--color-text-secondary)' }}>
            {uni.type === 'public' ? '公立' : '私立'}
          </span>
        </div>

        <h1 className="text-3xl md:text-4xl font-bold mb-1" style={{ color: 'var(--color-text-primary)' }}>
          {uni.name}
        </h1>
        <p className="text-lg mb-3" style={{ color: 'var(--color-text-muted)' }}>
          {uni.name_en}
        </p>

        <p className="text-base leading-relaxed mb-4" style={{ color: 'var(--color-text-secondary)' }}>
          {uni.description}
        </p>

        <div className="flex flex-wrap gap-2 mb-4">
          {tags.map(t => (
            <span key={t} className="text-xs font-medium px-3 py-1 rounded-full"
              style={{ backgroundColor: 'var(--color-bg-primary)', color: 'var(--color-text-secondary)' }}>
              {t}
            </span>
          ))}
        </div>

        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 pt-4"
          style={{ borderTop: '1px solid var(--color-border)' }}>
          <QuickStat label="QS 排名" value={`#${uni.qs_ranking || '-'}`} />
          <QuickStat label="学费范围" value={uni.tuition_min != null ? `${uni.tuition_min}-${uni.tuition_max} 万/年` : '-'} />
          <QuickStat label="地区" value={`${uni.region || '-'}`} />
          <QuickStat label="官网" value={uni.website ? '→ 访问' : '-'} link={uni.website} />
        </div>
      </div>

      {/* 项目列表 */}
      <h2 className="text-2xl font-bold mb-4" style={{ color: 'var(--color-text-primary)' }}>
        研究生项目 ({uni.programs?.length || 0})
      </h2>

      <div className="space-y-3">
        {uni.programs?.map(p => (
          <div key={p.id} className="rounded-xl p-5 transition-shadow"
            style={{ backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)', boxShadow: 'var(--shadow-card)' }}>
            <div className="flex flex-wrap items-start justify-between gap-3 mb-2">
              <div>
                <h3 className="text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
                  {p.name}
                </h3>
                <p className="text-sm" style={{ color: 'var(--color-text-muted)' }}>
                  {p.degree_level} · {p.major_category} · {p.language_of_instruction}
                </p>
              </div>
              {p.admission_requirement?.acceptance_rate != null && (
                <span className="text-sm font-bold px-3 py-1 rounded-full"
                  style={{
                    backgroundColor: p.admission_requirement.acceptance_rate <= 0.1 ? '#fef2f2' :
                      p.admission_requirement.acceptance_rate <= 0.3 ? '#fff7ed' : '#f0fdf4',
                    color: p.admission_requirement.acceptance_rate <= 0.1 ? '#dc2626' :
                      p.admission_requirement.acceptance_rate <= 0.3 ? '#c2410c' : '#16a34a',
                  }}>
                  录取率 {(p.admission_requirement.acceptance_rate * 100).toFixed(0)}%
                </span>
              )}
            </div>

            {/* 关键指标 */}
            <div className="grid grid-cols-2 md:grid-cols-4 gap-2 mt-3">
              <Metric label="GPA 要求" value={p.admission_requirement?.min_gpa} />
              <Metric label="TOEFL" value={p.admission_requirement?.min_toefl} />
              <Metric label="IELTS" value={p.admission_requirement?.min_ielts} />
              <Metric label="GRE" value={p.admission_requirement?.require_gre
                ? `≥${p.admission_requirement?.min_gre || '-'}`
                : '不要求'} />
              <Metric label="学费/年" value={p.tuition_per_year != null ? `${p.tuition_per_year} 万` : '-'} />
              <Metric label="学制" value={p.duration_years != null ? `${p.duration_years} 年` : '-'} />
              <Metric label="截止日期" value={p.application_deadline || '-'} />
              <Metric label="院校要求" value={p.admission_requirement?.school_tier_requirement || '-'} />
            </div>

            {/* 录取历史平均 */}
            {(p.admission_requirement?.avg_admitted_gpa || p.admission_requirement?.avg_admitted_toefl) && (
              <div className="mt-3 pt-3 text-sm flex flex-wrap gap-x-6 gap-y-1"
                style={{ borderTop: '1px solid var(--color-border)' }}>
                {p.admission_requirement.avg_admitted_gpa && (
                  <span style={{ color: 'var(--color-text-muted)' }}>
                    录取均 GPA: <strong style={{ color: 'var(--color-text-primary)' }}>{p.admission_requirement.avg_admitted_gpa}</strong>
                  </span>
                )}
                {p.admission_requirement.avg_admitted_toefl && (
                  <span style={{ color: 'var(--color-text-muted)' }}>
                    录取均 TOEFL: <strong style={{ color: 'var(--color-text-primary)' }}>{p.admission_requirement.avg_admitted_toefl}</strong>
                  </span>
                )}
                {p.admission_requirement.avg_admitted_ielts && (
                  <span style={{ color: 'var(--color-text-muted)' }}>
                    录取均 IELTS: <strong style={{ color: 'var(--color-text-primary)' }}>{p.admission_requirement.avg_admitted_ielts}</strong>
                  </span>
                )}
              </div>
            )}

            {/* 奖学金 + 备注 */}
            {(p.scholarship_info || p.admission_requirement?.notes) && (
              <div className="mt-3 pt-3 text-sm" style={{ borderTop: '1px solid var(--color-border)' }}>
                {p.scholarship_info && (
                  <p className="mb-1" style={{ color: 'var(--color-text-muted)' }}>
                    💰 {p.scholarship_info}
                  </p>
                )}
                {p.admission_requirement?.notes && (
                  <p style={{ color: 'var(--color-text-muted)' }}>
                    📝 {p.admission_requirement.notes}
                  </p>
                )}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}

function QuickStat({ label, value, link }) {
  const content = (
    <div>
      <div className="text-xs mb-0.5" style={{ color: 'var(--color-text-muted)' }}>{label}</div>
      <div className="text-base font-semibold" style={{ color: 'var(--color-text-primary)' }}>{value}</div>
    </div>
  )
  if (link) {
    return <a href={link} target="_blank" rel="noopener noreferrer"
      className="hover:underline" style={{ color: 'var(--color-accent-blue)' }}>{content}</a>
  }
  return content
}

function Metric({ label, value }) {
  return (
    <div className="text-center p-2 rounded-lg" style={{ backgroundColor: 'var(--color-bg-primary)' }}>
      <div className="text-xs mb-0.5" style={{ color: 'var(--color-text-muted)' }}>{label}</div>
      <div className="text-sm font-semibold" style={{ color: 'var(--color-text-primary)' }}>{value ?? '-'}</div>
    </div>
  )
}
