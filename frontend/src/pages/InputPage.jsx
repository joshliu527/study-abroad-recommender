import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import GPAScaleSwitch from '../components/GPAScaleSwitch'
import TestScoreInput from '../components/TestScoreInput'
import BudgetSlider from '../components/BudgetSlider'
import SoftBackgroundForm from '../components/SoftBackgroundForm'
import API from '../config'

const MAJORS = ['不限', 'CS', 'EE', 'Business', 'Data Science', 'Liberal Arts', 'Art', 'Medicine', 'Law']
const COUNTRIES = ['不限', '美国', '英国', '加拿大', '澳大利亚']
const TIERS = ['C9', '985', '211', '双非']

export default function InputPage() {
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)

  const [gpaScale, setGpaScale] = useState('4.0')
  const [gpa, setGpa] = useState('')
  const [schoolTier, setSchoolTier] = useState('985')
  const [majorCategory, setMajorCategory] = useState('不限')
  const [targetCountry, setTargetCountry] = useState('不限')
  const [toefl, setToefl] = useState('')
  const [ielts, setIelts] = useState('')

  const [scores, setScores] = useState({
    gre: '', gre_submitted: true,
    sat: '', sat_submitted: false,
    act: '', act_submitted: false,
    gmat: '', gmat_submitted: false,
  })

  const [budget, setBudget] = useState(30)
  const [softBg, setSoftBg] = useState({
    research_count: 0, internship_count: 0,
    papers_count: 0, competition_level: '无',
  })

  const handleScoreChange = (name, value) => setScores((s) => ({ ...s, [name]: value }))
  const handleScoreToggle = (name) => setScores((s) => ({ ...s, [name]: !s[name] }))

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)

    const body = {
      gpa: parseFloat(gpa),
      gpa_scale: gpaScale,
      school_tier: schoolTier,
      annual_budget: budget,
      research_count: softBg.research_count,
      internship_count: softBg.internship_count,
      papers_count: softBg.papers_count,
      competition_level: softBg.competition_level,
    }
    if (toefl) body.toefl = parseInt(toefl)
    if (ielts) body.ielts = parseFloat(ielts)
    if (targetCountry !== '不限') body.target_country = targetCountry
    if (majorCategory !== '不限') body.major_category = majorCategory
    if (scores.gre_submitted && scores.gre) body.gre = parseInt(scores.gre)
    body.gre_submitted = scores.gre_submitted
    if (scores.sat_submitted && scores.sat) body.sat = parseInt(scores.sat)
    body.sat_submitted = scores.sat_submitted
    if (scores.act_submitted && scores.act) body.act = parseInt(scores.act)
    body.act_submitted = scores.act_submitted
    if (scores.gmat_submitted && scores.gmat) body.gmat = parseInt(scores.gmat)
    body.gmat_submitted = scores.gmat_submitted

    try {
      const res = await fetch(`${API}/match`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
      })
      const data = await res.json()
      navigate('/results', { state: { results: data.results, count: data.count } })
    } catch {
      alert('请求失败，请确认后端服务已启动。')
    } finally {
      setLoading(false)
    }
  }

  const shared = (label) => ({
    backgroundColor: 'var(--color-bg-card)',
    border: '1px solid var(--color-border)',
    color: 'var(--color-text-primary)',
    className: `w-full rounded-lg px-4 py-2.5 text-sm transition-colors focus:outline-none focus:ring-2 ${label}`,
  })

  return (
    <div className="max-w-5xl mx-auto mt-8 md:mt-12 px-4 pb-16">
      <h1 className="text-3xl font-bold text-center mb-2" style={{ color: 'var(--color-text-primary)' }}>
        留学选校推荐系统
      </h1>
      <p className="text-center mb-8" style={{ color: 'var(--color-text-muted)' }}>
        填写以下信息，系统将智能匹配最佳留学项目
      </p>

      <form onSubmit={handleSubmit}>
        <div className="grid md:grid-cols-2 gap-6 md:gap-8">
          {/* ===== 左列 ===== */}
          <div className="space-y-5">
            <section className="rounded-2xl p-6 space-y-4" style={{
              backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)',
            }}>
              <h2 className="font-semibold text-xs uppercase tracking-wider" style={{ color: 'var(--color-text-muted)' }}>
                学术背景
              </h2>
              <GPAScaleSwitch scale={gpaScale} gpa={gpa} onScaleChange={setGpaScale} onGpaChange={setGpa} />

              <div>
                <label className="block text-sm font-medium mb-1.5" style={{ color: 'var(--color-text-secondary)' }}>本科学校层级</label>
                <div className="flex gap-1">
                  {TIERS.map((t) => (
                    <button key={t} type="button" onClick={() => setSchoolTier(t)}
                      className={`flex-1 py-2 text-sm rounded-lg font-medium transition-all ${
                        schoolTier === t ? 'text-white shadow-sm' : ''
                      }`}
                      style={schoolTier === t
                        ? { background: 'linear-gradient(135deg, #b8753e, #c8983e)' }
                        : { border: '1px solid var(--color-border)', color: 'var(--color-text-muted)' }
                      }>{t}</button>
                  ))}
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium mb-1.5" style={{ color: 'var(--color-text-secondary)' }}>意向专业</label>
                <select value={majorCategory} onChange={(e) => setMajorCategory(e.target.value)}
                  className="w-full rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:ring-2"
                  style={{ backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)', color: 'var(--color-text-primary)' }}>
                  {MAJORS.map((m) => <option key={m} value={m}>{m}</option>)}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium mb-1.5" style={{ color: 'var(--color-text-secondary)' }}>意向国家</label>
                <select value={targetCountry} onChange={(e) => setTargetCountry(e.target.value)}
                  className="w-full rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:ring-2"
                  style={{ backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)', color: 'var(--color-text-primary)' }}>
                  {COUNTRIES.map((c) => <option key={c} value={c}>{c}</option>)}
                </select>
              </div>
            </section>

            <section className="rounded-2xl p-6" style={{
              backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)',
            }}>
              <h2 className="font-semibold text-xs uppercase tracking-wider mb-3" style={{ color: 'var(--color-text-muted)' }}>
                语言能力
              </h2>
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-sm font-medium mb-1.5" style={{ color: 'var(--color-text-secondary)' }}>托福 TOEFL</label>
                  <input type="number" value={toefl} onChange={(e) => setToefl(e.target.value)}
                    placeholder="例如 100" className="w-full rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:ring-2"
                    style={{ backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)', color: 'var(--color-text-primary)' }} />
                </div>
                <div>
                  <label className="block text-sm font-medium mb-1.5" style={{ color: 'var(--color-text-secondary)' }}>雅思 IELTS</label>
                  <input type="number" step="0.1" value={ielts} onChange={(e) => setIelts(e.target.value)}
                    placeholder="例如 7.0" className="w-full rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:ring-2"
                    style={{ backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)', color: 'var(--color-text-primary)' }} />
                </div>
              </div>
            </section>
          </div>

          {/* ===== 右列 ===== */}
          <div className="space-y-5">
            <section className="rounded-2xl p-6 space-y-3" style={{
              backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)',
            }}>
              <h2 className="font-semibold text-xs uppercase tracking-wider" style={{ color: 'var(--color-text-muted)' }}>
                标准化考试
              </h2>
              <TestScoreInput label="GRE" name="gre" value={scores.gre} submitted={scores.gre_submitted}
                onChange={handleScoreChange} onToggle={() => handleScoreToggle('gre_submitted')} placeholder="例如 320" />
              <TestScoreInput label="SAT" name="sat" value={scores.sat} submitted={scores.sat_submitted}
                onChange={handleScoreChange} onToggle={() => handleScoreToggle('sat_submitted')} placeholder="例如 1500" />
              <TestScoreInput label="ACT" name="act" value={scores.act} submitted={scores.act_submitted}
                onChange={handleScoreChange} onToggle={() => handleScoreToggle('act_submitted')} placeholder="例如 34" />
              <TestScoreInput label="GMAT（商科）" name="gmat" value={scores.gmat} submitted={scores.gmat_submitted}
                onChange={handleScoreChange} onToggle={() => handleScoreToggle('gmat_submitted')} placeholder="例如 700" />
            </section>

            <section className="rounded-2xl p-6" style={{
              backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)',
            }}>
              <BudgetSlider value={budget} onChange={setBudget} />
            </section>

            <section className="rounded-2xl p-6" style={{
              backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)',
            }}>
              <SoftBackgroundForm data={softBg} onChange={setSoftBg} />
            </section>
          </div>
        </div>

        <div className="mt-8 text-center">
          <button
            type="submit" disabled={loading || !gpa}
            className="inline-flex items-center gap-2 px-10 py-4 rounded-xl text-white text-lg font-semibold transition-all hover:opacity-90 disabled:opacity-50 shadow-lg hover:shadow-xl"
            style={{ background: 'linear-gradient(135deg, #b8753e, #c8983e)' }}>
            {loading && (
              <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24" fill="none">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
              </svg>
            )}
            {loading ? '正在匹配...' : '开始匹配'}
          </button>
        </div>
      </form>
    </div>
  )
}
