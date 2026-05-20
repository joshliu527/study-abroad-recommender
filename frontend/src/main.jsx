import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import { ThemeProvider } from './contexts/ThemeContext'
import { CompareProvider } from './contexts/CompareContext'
import './index.css'
import App from './App.jsx'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <BrowserRouter>
      <ThemeProvider>
        <CompareProvider>
          <App />
        </CompareProvider>
      </ThemeProvider>
    </BrowserRouter>
  </StrictMode>,
)
