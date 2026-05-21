import React, { useState, useEffect } from 'react'
import './Settings.css'

function Settings() {
  const [settings, setSettings] = useState({
    userName: 'User',
    userAge: '',
    avatars: '😊',
    darkMode: false,
    notifications: true,
    dailyReminder: true,
    goalReminder: true,
    weeklySummary: true,
    reminderTime: '09:00',
    eveningReminder: '20:00',
    moodTracker: true,
    journalTracker: true,
    triggerTracker: true,
    sleepTracker: true,
    exerciseTracker: true,
    defaultScale: '10',
    showGraphs: true,
    anonymousMode: false,
    localOnlyMode: false,
    soundEffects: true,
    autoSave: true,
    fontSize: 'medium',
    contrastMode: false,
    voicePrompts: false,
    language: 'English'
  })

  useEffect(() => {
    const savedSettings = JSON.parse(localStorage.getItem('appSettings') || '{}')
    if (Object.keys(savedSettings).length > 0) {
      setSettings(prev => ({ ...prev, ...savedSettings }))
    }
  }, [])

  useEffect(() => {
    localStorage.setItem('appSettings', JSON.stringify(settings))
  }, [settings])

  const updateSetting = (key, value) => {
    setSettings(prev => ({ ...prev, [key]: value }))
  }

  const saveAllEntries = () => {
    const moods = JSON.parse(localStorage.getItem('moodEntries') || '[]')
    const journals = JSON.parse(localStorage.getItem('journalEntries') || '[]')
    const triggers = JSON.parse(localStorage.getItem('triggerEntries') || '[]')
    const reminders = JSON.parse(localStorage.getItem('reminders') || '[]')
    const goals = JSON.parse(localStorage.getItem('goals') || '[]')
    const affirmations = JSON.parse(localStorage.getItem('affirmationFavorites') || '[]')
    const interventionData = JSON.parse(localStorage.getItem('completedInterventions') || '[]')
    const milestones = JSON.parse(localStorage.getItem('viewedMilestones') || '[]')
    
    const allData = {
      savedAt: new Date().toISOString(),
      moodEntries: moods,
      journalEntries: journals,
      triggerEntries: triggers,
      reminders: reminders,
      goals: goals,
      affirmationFavorites: affirmations,
      completedInterventions: interventionData,
      viewedMilestones: milestones,
      settings: settings
    }
    
    localStorage.setItem('savedBackup', JSON.stringify(allData))
    alert(`✅ Saved! \nMoods: ${moods.length}\nJournals: ${journals.length}\nTriggers: ${triggers.length}\nGoals: ${goals.length}\nReminders: ${reminders.length}`)
  }

  const exportData = (format) => {
    const moods = JSON.parse(localStorage.getItem('moodEntries') || '[]')
    const journals = JSON.parse(localStorage.getItem('journalEntries') || '[]')
    const triggers = JSON.parse(localStorage.getItem('triggerEntries') || '[]')
    const reminders = JSON.parse(localStorage.getItem('reminderEntries') || '[]')
    const goals = JSON.parse(localStorage.getItem('goals') || '[]')
    const affirmations = JSON.parse(localStorage.getItem('affirmations') || '[]')
    
    const data = {
      exportDate: new Date().toISOString(),
      moods,
      journals,
      triggers,
      reminders,
      goals,
      affirmations,
      settings
    }

    let blob, filename, type
    
    if (format === 'json') {
      blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
      filename = `mental-health-data-${new Date().toISOString().split('T')[0]}.json`
    } else if (format === 'csv') {
      const csvRows = ['Type,Date,Data']
      moods.forEach(m => csvRows.push(`Mood,${m.date},Level:${m.mood},Stress:${m.stress}`))
      journals.forEach(j => csvRows.push(`Journal,${j.date},${j.title}`))
      triggers.forEach(t => csvRows.push(`Trigger,${t.date},${t.name}`))
      blob = new Blob([csvRows.join('\n')], { type: 'text/csv' })
      filename = `mental-health-data-${new Date().toISOString().split('T')[0]}.csv`
    } else {
      blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
      filename = `mental-health-data-${new Date().toISOString().split('T')[0]}.json`
    }
    
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = filename
    a.click()
    URL.revokeObjectURL(url)
  }

  const clearHistory = () => {
    if (window.confirm('Are you sure you want to clear all your data? This cannot be undone.')) {
      localStorage.removeItem('moodEntries')
      localStorage.removeItem('journalEntries')
      localStorage.removeItem('triggerEntries')
      localStorage.removeItem('reminderEntries')
      localStorage.removeItem('goals')
      localStorage.removeItem('affirmations')
      localStorage.removeItem('goalMilestones')
      localStorage.removeItem('moodHistory')
      alert('All data cleared!')
      window.location.reload()
    }
  }

  const categories = [
    { id: 'profile', label: 'Profile', icon: '👤' },
    { id: 'notifications', label: 'Notifications', icon: '🔔' },
    { id: 'privacy', label: 'Privacy', icon: '🔒' },
    { id: 'tracking', label: 'Tracking', icon: '📊' },
    { id: 'customize', label: 'Customize', icon: '🎨' },
    { id: 'support', label: 'Support', icon: '❓' }
  ]

  const [activeSection, setActiveSection] = useState('profile')

  return (
    <div className="settings-page">
      <div className="settings-header-box">
        <h1>⚙️ Settings</h1>
        <p className="settings-subtitle">Personalize your mental health journey</p>
      </div>

      <div className="settings-container">
        <div className="settings-nav">
          {categories.map(cat => (
            <button
              key={cat.id}
              className={`nav-item ${activeSection === cat.id ? 'active' : ''}`}
              onClick={() => setActiveSection(cat.id)}
            >
              <span className="nav-icon">{cat.icon}</span>
              <span className="nav-label">{cat.label}</span>
            </button>
          ))}
        </div>

        <div className="settings-content">
          {activeSection === 'profile' && (
            <div className="settings-section">
              <h2>👤 Profile & Personalization</h2>
              
              <div className="setting-item">
                <label>Display Name</label>
                <input
                  type="text"
                  value={settings.userName}
                  onChange={(e) => updateSetting('userName', e.target.value)}
                  placeholder="Enter your name"
                />
              </div>

              <div className="setting-item">
                <label>Age (optional)</label>
                <input
                  type="number"
                  value={settings.userAge}
                  onChange={(e) => updateSetting('userAge', e.target.value)}
                  placeholder="Enter your age"
                  min="1"
                  max="120"
                />
              </div>

              <div className="setting-item">
                <label>Avatar</label>
                <div className="avatar-selector">
                  {['😊', '😌', '🌟', '💪', '🌈', '🦋', '🌸', '💙', '🌻', '⭐'].map(avatar => (
                    <button
                      key={avatar}
                      className={`avatar-btn ${settings.avatars === avatar ? 'active' : ''}`}
                      onClick={() => updateSetting('avatars', avatar)}
                    >
                      {avatar}
                    </button>
                  ))}
                </div>
              </div>

              <div className="setting-item">
                <label>Theme</label>
                <div className="theme-selector">
                  <button
                    className={`theme-btn ${!settings.darkMode ? 'active' : ''}`}
                    onClick={() => updateSetting('darkMode', false)}
                  >
                    ☀️ Light
                  </button>
                  <button
                    className={`theme-btn ${settings.darkMode ? 'active' : ''}`}
                    onClick={() => updateSetting('darkMode', true)}
                  >
                    🌙 Dark
                  </button>
                </div>
              </div>

              <div className="setting-item">
                <label>Language</label>
                <select
                  value={settings.language}
                  onChange={(e) => updateSetting('language', e.target.value)}
                >
                  <option value="English">English</option>
                  <option value="Spanish">Spanish</option>
                  <option value="French">French</option>
                  <option value="German">German</option>
                  <option value="Chinese">Chinese</option>
                  <option value="Japanese">Japanese</option>
                  <option value="Portuguese">Portuguese</option>
                </select>
              </div>
            </div>
          )}

          {activeSection === 'notifications' && (
            <div className="settings-section">
              <h2>🔔 Notifications</h2>
              
              <div className="setting-item">
                <div className="setting-info">
                  <label>Enable Notifications</label>
                  <p>Receive reminders and updates</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.notifications}
                    onChange={(e) => updateSetting('notifications', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Daily Mood Check-in</label>
                  <p>Remind me to log my mood daily</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.dailyReminder}
                    onChange={(e) => updateSetting('dailyReminder', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              {settings.dailyReminder && (
                <div className="setting-item">
                  <label>Morning Reminder Time</label>
                  <input
                    type="time"
                    value={settings.reminderTime}
                    onChange={(e) => updateSetting('reminderTime', e.target.value)}
                  />
                </div>
              )}

              <div className="setting-item">
                <div className="setting-info">
                  <label>Evening Check-in</label>
                  <p>Evening mood & journal reminder</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.eveningReminder}
                    onChange={(e) => updateSetting('eveningReminder', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              {settings.eveningReminder && (
                <div className="setting-item">
                  <label>Evening Reminder Time</label>
                  <input
                    type="time"
                    value={settings.eveningReminderTime || '20:00'}
                    onChange={(e) => updateSetting('eveningReminderTime', e.target.value)}
                  />
                </div>
              )}

              <div className="setting-item">
                <div className="setting-info">
                  <label>Goal Progress Alerts</label>
                  <p>Notify when goals progress</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.goalReminder}
                    onChange={(e) => updateSetting('goalReminder', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Weekly Summary</label>
                  <p>Receive weekly progress report</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.weeklySummary}
                    onChange={(e) => updateSetting('weeklySummary', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>
            </div>
          )}

          {activeSection === 'privacy' && (
            <div className="settings-section">
              <h2>🔒 Data & Privacy</h2>
              
              <div className="setting-item">
                <div className="setting-info">
                  <label>Local-Only Mode</label>
                  <p>Store data only on this device</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.localOnlyMode}
                    onChange={(e) => updateSetting('localOnlyMode', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Anonymous Mode</label>
                  <p>Don't store personal identifiers</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.anonymousMode}
                    onChange={(e) => updateSetting('anonymousMode', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <label>Save All Entries</label>
                <p>Save all entries to localStorage backup</p>
                <button onClick={saveAllEntries} className="save-btn">
                  💾 Save All
                </button>
              </div>

              <div className="setting-item">
                <label>Export Data</label>
                <p>Download all your data</p>
                <div className="export-buttons">
                  <button onClick={() => exportData('json')} className="action-btn">
                    📥 JSON
                  </button>
                  <button onClick={() => exportData('csv')} className="action-btn">
                    📊 CSV
                  </button>
                </div>
              </div>

              <div className="setting-item danger">
                <label>Clear All Data</label>
                <p>Permanently delete all your entries</p>
                <button onClick={clearHistory} className="danger-btn">
                  🗑️ Clear History
                </button>
              </div>
            </div>
          )}

          {activeSection === 'tracking' && (
            <div className="settings-section">
              <h2>📊 Tracking Preferences</h2>
              
              <div className="setting-item">
                <div className="setting-info">
                  <label>Mood Tracking</label>
                  <p>Track daily moods</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.moodTracker}
                    onChange={(e) => updateSetting('moodTracker', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Journal Tracking</label>
                  <p>Track journal entries</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.journalTracker}
                    onChange={(e) => updateSetting('journalTracker', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Trigger Tracking</label>
                  <p>Identify stress triggers</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.triggerTracker}
                    onChange={(e) => updateSetting('triggerTracker', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Sleep Tracking</label>
                  <p>Track sleep patterns</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.sleepTracker}
                    onChange={(e) => updateSetting('sleepTracker', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Exercise Tracking</label>
                  <p>Track physical activity</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.exerciseTracker}
                    onChange={(e) => updateSetting('exerciseTracker', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <hr className="setting-divider" />

              <div className="setting-item">
                <label>Default Rating Scale</label>
                <select
                  value={settings.defaultScale}
                  onChange={(e) => updateSetting('defaultScale', e.target.value)}
                >
                  <option value="5">1-5 Scale</option>
                  <option value="10">1-10 Scale</option>
                  <option value="emoji">Emoji Scale</option>
                </select>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Show Graphs</label>
                  <p>Display visualizations</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.showGraphs}
                    onChange={(e) => updateSetting('showGraphs', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <hr className="setting-divider" />
              
              <h3>♿ Accessibility</h3>

              <div className="setting-item">
                <label>Font Size</label>
                <select
                  value={settings.fontSize}
                  onChange={(e) => updateSetting('fontSize', e.target.value)}
                >
                  <option value="small">Small</option>
                  <option value="medium">Medium</option>
                  <option value="large">Large</option>
                  <option value="xlarge">Extra Large</option>
                </select>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>High Contrast</label>
                  <p>Increase text contrast</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.contrastMode}
                    onChange={(e) => updateSetting('contrastMode', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Voice Prompts</label>
                  <p>Enable audio feedback</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.voicePrompts}
                    onChange={(e) => updateSetting('voicePrompts', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>
            </div>
          )}

          {activeSection === 'customize' && (
            <div className="settings-section">
              <h2>🎨 Customization</h2>
              
              <div className="setting-item">
                <label>Theme</label>
                <div className="theme-selector">
                  <button
                    className={`theme-btn ${!settings.darkMode ? 'active' : ''}`}
                    onClick={() => updateSetting('darkMode', false)}
                  >
                    ☀️ Light
                  </button>
                  <button
                    className={`theme-btn ${settings.darkMode ? 'active' : ''}`}
                    onClick={() => updateSetting('darkMode', true)}
                  >
                    🌙 Dark
                  </button>
                </div>
              </div>

              <div className="setting-item">
                <label>Rating Scale</label>
                <select
                  value={settings.defaultScale}
                  onChange={(e) => updateSetting('defaultScale', e.target.value)}
                >
                  <option value="5">1-5 Stars</option>
                  <option value="10">1-10 Scale</option>
                  <option value="emoji">Emoji Scale</option>
                </select>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Sound Effects</label>
                  <p>Play sounds for actions</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.soundEffects !== false}
                    onChange={(e) => updateSetting('soundEffects', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <div className="setting-info">
                  <label>Auto-save Entries</label>
                  <p>Save entries automatically</p>
                </div>
                <label className="switch">
                  <input
                    type="checkbox"
                    checked={settings.autoSave !== false}
                    onChange={(e) => updateSetting('autoSave', e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              </div>

              <div className="setting-item">
                <label>Language</label>
                <select
                  value={settings.language}
                  onChange={(e) => updateSetting('language', e.target.value)}
                >
                  <option value="English">English</option>
                  <option value="Spanish">Spanish</option>
                  <option value="French">French</option>
                  <option value="German">German</option>
                  <option value="Chinese">Chinese</option>
                </select>
              </div>
            </div>
          )}

          {activeSection === 'support' && (
            <div className="settings-section">
              <h2>❓ Support</h2>
              
              <div className="setting-item">
                <label>Help & FAQ</label>
                <p>Get answers to common questions</p>
                <button className="action-btn">📖 View FAQ</button>
              </div>

              <div className="setting-item">
                <label>Send Feedback</label>
                <p>Help us improve the app</p>
                <button className="action-btn">💬 Send Feedback</button>
              </div>

              <div className="setting-item about">
                <label>About</label>
                <div className="about-info">
                  <p><strong>Mental Health Tracker</strong></p>
                  <p>Version 1.0.0</p>
                  <p>Your personal wellness companion</p>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default Settings