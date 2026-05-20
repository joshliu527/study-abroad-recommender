import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Footer from './components/Footer'
import BrowsePage from './pages/BrowsePage'
import UniversityDetail from './pages/UniversityDetail'
import InputPage from './pages/InputPage'
import ResultsPage from './pages/ResultsPage'
import ComparePage from './pages/ComparePage'

function App() {
  return (
    <div className="min-h-screen flex flex-col" style={{ backgroundColor: 'var(--color-bg-primary)' }}>
      <Navbar />
      <main className="flex-1">
        <Routes>
          <Route path="/" element={<BrowsePage />} />
          <Route path="/university/:id" element={<UniversityDetail />} />
          <Route path="/match" element={<InputPage />} />
          <Route path="/results" element={<ResultsPage />} />
          <Route path="/compare" element={<ComparePage />} />
        </Routes>
      </main>
      <Footer />
    </div>
  )
}

export default App
