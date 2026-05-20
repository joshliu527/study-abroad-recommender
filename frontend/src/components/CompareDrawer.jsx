import { useNavigate } from 'react-router-dom'
import { useCompare } from '../contexts/CompareContext'

/** 右侧滑入对比抽屉 */
export default function CompareDrawer({ open, onClose }) {
  const { compareList, removeFromCompare, clearCompare } = useCompare()
  const navigate = useNavigate()

  return (
    <>
      {/* 遮罩 */}
      {open && (
        <div className="fixed inset-0 z-40 bg-black/30" onClick={onClose} />
      )}

      {/* 抽屉 */}
      <div
        className={`fixed top-0 right-0 h-full w-80 max-w-[85vw] z-50 shadow-2xl transition-transform duration-300 ${
          open ? 'translate-x-0' : 'translate-x-full'
        }`}
        style={{ backgroundColor: 'var(--color-bg-secondary)' }}
      >
        <div className="flex items-center justify-between p-4 border-b" style={{ borderColor: 'var(--color-border)' }}>
          <h3 className="font-semibold" style={{ color: 'var(--color-text-primary)' }}>
            对比列表 ({compareList.length}/5)
          </h3>
          <button onClick={onClose} className="text-xl" style={{ color: 'var(--color-text-muted)' }}>
            ×
          </button>
        </div>

        <div className="p-4 space-y-2 overflow-auto" style={{ maxHeight: 'calc(100vh - 200px)' }}>
          {compareList.length === 0 ? (
            <p className="text-sm text-center py-8" style={{ color: 'var(--color-text-muted)' }}>
              暂未添加项目，点击卡片上的 "+对比" 按钮添加。
            </p>
          ) : (
            compareList.map((item) => (
              <div
                key={item.program_id}
                className="flex items-center justify-between p-3 rounded-lg"
                style={{ backgroundColor: 'var(--color-bg-card)', border: '1px solid var(--color-border)' }}
              >
                <div className="min-w-0 flex-1">
                  <p className="text-sm font-medium truncate" style={{ color: 'var(--color-text-primary)' }}>
                    {item.university_name}
                  </p>
                  <p className="text-xs truncate" style={{ color: 'var(--color-text-muted)' }}>
                    {item.program_name}
                  </p>
                </div>
                <button
                  onClick={() => removeFromCompare(item.program_id)}
                  className="ml-2 text-xs text-red-500 hover:text-red-700 shrink-0"
                >
                  移除
                </button>
              </div>
            ))
          )}
        </div>

        {/* 底部操作 */}
        {compareList.length > 0 && (
          <div
            className="absolute bottom-0 left-0 right-0 p-4 border-t space-y-2"
            style={{ backgroundColor: 'var(--color-bg-secondary)', borderColor: 'var(--color-border)' }}
          >
            <button
              onClick={() => { navigate('/compare'); onClose() }}
              className="w-full py-2.5 rounded-lg text-white text-sm font-medium transition-opacity hover:opacity-90"
              style={{ background: 'linear-gradient(135deg, #b8753e, #c8983e)' }}
            >
              开始对比
            </button>
            <button
              onClick={clearCompare}
              className="w-full py-2 rounded-lg text-sm transition-colors"
              style={{ color: 'var(--color-text-muted)' }}
            >
              清空列表
            </button>
          </div>
        )}
      </div>
    </>
  )
}
