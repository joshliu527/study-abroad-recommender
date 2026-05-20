import { Link, useLocation } from 'react-router-dom'
import { useTheme } from '../contexts/ThemeContext'
import { useCompare } from '../contexts/CompareContext'

export default function Navbar() {
  const { theme, toggleTheme } = useTheme()
  const { compareList } = useCompare()
  const location = useLocation()

  const isActive = (path) => location.pathname === path
  const activeStyle = {
    backgroundColor: 'var(--color-accent)',
    color: '#fff',
  }
  const inactiveStyle = { color: 'var(--color-text-secondary)' }

  return (
    <nav
      className="sticky top-0 z-50 border-b backdrop-blur-lg"
      style={{
        backgroundColor: 'var(--color-bg-secondary)',
        borderColor: 'var(--color-border)',
        opacity: 0.95,
      }}
    >
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <Link to="/" className="flex items-center gap-2 shrink-0">
            <div className="w-9 h-9 rounded-lg flex items-center justify-center text-white font-bold text-lg"
              style={{ background: 'linear-gradient(135deg, #b8753e, #c8983e)' }}>
              留
            </div>
            <span className="font-bold text-lg hidden sm:block" style={{ color: 'var(--color-text-primary)' }}>
              留学选校
            </span>
          </Link>

          {/* Nav Links */}
          <div className="flex items-center gap-1">
            <Link
              to="/"
              className="px-3 py-2 rounded-lg text-base font-medium transition-colors"
              style={isActive('/') || isActive('/university') ? activeStyle : inactiveStyle}
            >
              浏览大学
            </Link>
            <Link
              to="/match"
              className="px-3 py-2 rounded-lg text-base font-medium transition-colors"
              style={isActive('/match') || isActive('/results') ? activeStyle : inactiveStyle}
            >
              选校匹配
            </Link>
            <Link
              to="/compare"
              className="px-3 py-2 rounded-lg text-base font-medium transition-colors flex items-center gap-1"
              style={isActive('/compare') ? activeStyle : inactiveStyle}
            >
              对比
              {compareList.length > 0 && (
                <span className="text-xs px-1.5 py-0.5 rounded-full"
                  style={{ backgroundColor: isActive('/compare') ? 'rgba(255,255,255,0.3)' : 'var(--color-accent)', color: '#fff' }}>
                  {compareList.length}
                </span>
              )}
            </Link>

            {/* 暗色模式切换 */}
            <button
              onClick={toggleTheme}
              className="ml-2 p-2 rounded-lg transition-colors hover:opacity-80"
              style={{ color: 'var(--color-text-secondary)' }}
              aria-label="切换颜色模式"
            >
              {theme === 'light' ? (
                <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
                  <path strokeLinecap="round" strokeLinejoin="round" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" />
                </svg>
              ) : (
                <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
                  <path strokeLinecap="round" strokeLinejoin="round" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" />
                </svg>
              )}
            </button>
          </div>
        </div>
      </div>
    </nav>
  )
}
