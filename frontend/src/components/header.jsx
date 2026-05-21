import React from 'react'
import './Header.css'

function Header({ user, onLogout, darkMode, onToggleTheme }) {
  const currentDate = new Date().toLocaleDateString('en-US', {
    weekday: 'long',
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  })

  const saveAllData = () => {
    const dataToSave = {
      savedAt: new Date().toISOString(),
      moodEntries: JSON.parse(localStorage.getItem('moodEntries') || '[]'),
      journalEntries: JSON.parse(localStorage.getItem('journalEntries') || '[]'),
      triggerEntries: JSON.parse(localStorage.getItem('triggerEntries') || '[]'),
      reminders: JSON.parse(localStorage.getItem('reminders') || '[]'),
      goals: JSON.parse(localStorage.getItem('goals') || '[]'),
      affirmationFavorites: JSON.parse(localStorage.getItem('affirmationFavorites') || '[]'),
      completedInterventions: JSON.parse(localStorage.getItem('completedInterventions') || '[]'),
      settings: JSON.parse(localStorage.getItem('appSettings') || '{}'),
    }
    localStorage.setItem('allDataBackup', JSON.stringify(dataToSave))
    alert(`✅ All data saved!\n\nMoods: ${dataToSave.moodEntries.length}\nJournals: ${dataToSave.journalEntries.length}\nTriggers: ${dataToSave.triggerEntries.length}\nGoals: ${dataToSave.goals.length}`)
  }

  return (
    <header className="header">
      <div className="header-left">
        <div className="app-title">
          <span className="app-icon">🧠❤️</span>
          <h1>Mental Health Tracker</h1>
        </div>
      </div>
      <div className="header-center">
        <p className="current-date">{currentDate}</p>
      </div>
      <div className="header-right">
        <button className="save-all-btn" onClick={saveAllData} title="Save all data">
          💾 Save
        </button>
        <button className="theme-btn" onClick={onToggleTheme} title="Toggle theme">
          {darkMode ? '☀️' : '🌙'}
        </button>
        <div className="user-info">
          <span className="user-name">{user?.name}</span>
          <button className="logout-btn" onClick={onLogout}>
            🚪 Logout
          </button>
        </div>
      </div>
    </header>
  )
}

export default Header