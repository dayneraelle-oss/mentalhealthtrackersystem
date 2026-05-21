import React, { useState, useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { GoogleOAuthProvider } from '@react-oauth/google'
import Login from './pages/Login'
import Sidebar from './components/sidebar'
import Header from './components/header'
import DailyCheckIn from './pages/DailyCheckIn'
import JournalPage from './pages/JournalPage'
import GoalsPage from './pages/GoalsPage'
import VisualizationPage from './pages/VisualizationPage'
import SummaryPage from './pages/SummaryPage'
import Settings from './pages/Settings'
import DailyAffirmations from './components/DailyAffirmations'
import GoalsMotivation from './components/GoalsMotivation'
import api from './services/api'
import './App.css'

const GOOGLE_CLIENT_ID = process.env.REACT_APP_GOOGLE_CLIENT_ID || ''

function App() {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)
  const [darkMode, setDarkMode] = useState(false)

  useEffect(() => {
    const savedSettings = JSON.parse(localStorage.getItem('appSettings') || '{}')
    if (savedSettings.darkMode) {
      setDarkMode(true)
      document.documentElement.setAttribute('data-theme', 'dark')
    }
    if (savedSettings.fontSize) {
      document.documentElement.style.fontSize = savedSettings.fontSize === 'small' ? '14px' : savedSettings.fontSize === 'large' ? '18px' : savedSettings.fontSize === 'xlarge' ? '20px' : '16px'
    }
    if (savedSettings.contrastMode) {
      document.documentElement.setAttribute('data-contrast', 'high')
    }
  }, [])

  const toggleTheme = () => {
    const newMode = !darkMode
    setDarkMode(newMode)
    document.documentElement.setAttribute('data-theme', newMode ? 'dark' : 'light')
    const savedSettings = JSON.parse(localStorage.getItem('appSettings') || '{}')
    localStorage.setItem('appSettings', JSON.stringify({ ...savedSettings, darkMode: newMode }))
  }

  useEffect(() => {
    const checkAuth = async () => {
      try {
        const token = localStorage.getItem('authToken')
        if (token) {
          const userData = await api.get('/auth/me')
          setUser(userData)
        }
      } catch {
        localStorage.removeItem('authToken')
        localStorage.removeItem('refreshToken')
      } finally {
        setLoading(false)
      }
    }

    checkAuth()
  }, [])

  const handleLogout = () => {
    localStorage.removeItem('authToken')
    localStorage.removeItem('refreshToken')
    setUser(null)
  }

  const handleLogin = (userData) => {
    setUser(userData)
  }

  if (loading) {
    return <div className="loading">Loading...</div>
  }

  if (!user) {
    return (
      <GoogleOAuthProvider clientId={GOOGLE_CLIENT_ID}>
        <Login onLogin={handleLogin} />
      </GoogleOAuthProvider>
    )
  }

  return (
    <Router>
      <div className="app-container">
        <Sidebar />
        <div className="main-content">
          <Header user={user} onLogout={handleLogout} darkMode={darkMode} onToggleTheme={toggleTheme} />
          <div className="page-content">
            <Routes>
              <Route path="/" element={<DailyCheckIn />} />
              <Route path="/journal" element={<JournalPage />} />
              <Route path="/goals" element={<GoalsMotivation />} />
              <Route path="/affirmations" element={<DailyAffirmations />} />
              <Route path="/visualization" element={<VisualizationPage />} />
              <Route path="/summary" element={<SummaryPage />} />
              <Route path="/settings" element={<Settings />} />
            </Routes>
          </div>
        </div>
      </div>
    </Router>
  )
}

export default App
