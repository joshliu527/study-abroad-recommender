import { useState } from 'react'

/** PDF 导出按钮 — 使用 jsPDF + html2canvas 生成报告 */
export default function ExportPDF({ results }) {
  const [loading, setLoading] = useState(false)

  const exportPDF = async () => {
    setLoading(true)
    try {
      const { default: jsPDF } = await import('jspdf')
      const { default: html2canvas } = await import('html2canvas')

      const pdf = new jsPDF('p', 'mm', 'a4')
      const pageWidth = pdf.internal.pageSize.getWidth()
      const pageHeight = pdf.internal.pageSize.getHeight()
      const margin = 10
      let yOffset = margin

      // 标题
      pdf.setFontSize(18)
      pdf.setTextColor(184, 117, 62)
      pdf.text('留学选校推荐报告', margin, yOffset)
      yOffset += 12

      pdf.setFontSize(10)
      pdf.setTextColor(100, 100, 100)
      pdf.text(`生成日期: ${new Date().toLocaleDateString('zh-CN')}`, margin, yOffset)
      yOffset += 10

      // 每条结果
      for (let i = 0; i < results.length; i++) {
        const item = results[i]

        if (yOffset > pageHeight - 50) {
          pdf.addPage()
          yOffset = margin
        }

        // 排名标签
        pdf.setFillColor(184, 117, 62)
        pdf.setTextColor(255, 255, 255)
        pdf.setFontSize(10)
        pdf.text(`#${i + 1}`, margin, yOffset)

        // 学校名称
        pdf.setTextColor(30, 41, 59)
        pdf.setFontSize(13)
        pdf.text(`${item.university_name}`, margin + 12, yOffset)
        yOffset += 6

        // 匹配信息
        pdf.setFontSize(9)
        pdf.setTextColor(100, 100, 100)
        pdf.text(
          `${item.match_label} | 匹配度: ${item.match_score}% | ${item.country} | QS #${item.qs_ranking || '-'} | GPA: ${item.min_gpa}`,
          margin, yOffset
        )
        yOffset += 5

        pdf.text(
          `项目: ${item.program_name} (${item.degree_level}) | 学费: ${item.tuition_per_year || '-'} 万/年 | 截止: ${item.application_deadline || '-'}`,
          margin, yOffset
        )
        yOffset += 8
      }

      // 页脚
      pdf.setFontSize(8)
      pdf.setTextColor(150, 150, 150)
      pdf.text('报告由 留学选校推荐系统 生成 — 数据仅供参考', margin, pageHeight - 10)

      pdf.save('留学选校推荐报告.pdf')
    } catch (err) {
      console.error('PDF export failed:', err)
      alert('PDF 导出失败，请重试。')
    } finally {
      setLoading(false)
    }
  }

  return (
    <button
      onClick={exportPDF}
      disabled={loading}
      className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-all ${
        loading ? 'opacity-60' : 'hover:opacity-90'
      }`}
      style={{
        backgroundColor: 'var(--color-bg-card)',
        border: '1px solid var(--color-border)',
        color: 'var(--color-text-primary)',
      }}
    >
      {loading ? (
        <svg className="animate-spin h-4 w-4" viewBox="0 0 24 24" fill="none">
          <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
          <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
        </svg>
      ) : (
        <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
          <path strokeLinecap="round" strokeLinejoin="round" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
        </svg>
      )}
      {loading ? '生成中...' : '导出 PDF 报告'}
    </button>
  )
}
