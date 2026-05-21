import React, { useState, useEffect } from 'react'
import './SummaryPage.css'

function SummaryPage() {
  const [entries, setEntries] = useState({
    moods: [],
    journals: [],
    triggers: [],
    reminders: [],
    goals: [],
    wordFlow: []
  })

  useEffect(() => {
    loadEntries()
  }, [])

  const loadEntries = () => {
    const savedMoods = JSON.parse(localStorage.getItem('moodEntries') || '[]')
    const savedJournals = JSON.parse(localStorage.getItem('journalEntries') || '[]')
    const savedTriggers = JSON.parse(localStorage.getItem('triggerEntries') || '[]')
    const savedReminders = JSON.parse(localStorage.getItem('reminderEntries') || '[]')
    const savedGoals = JSON.parse(localStorage.getItem('goals') || '[]')
    const savedWordFlow = JSON.parse(localStorage.getItem('wordFlowEntries') || '[]')

    console.log('Loading goals:', savedGoals.length)

    setEntries({
      moods: savedMoods,
      journals: savedJournals,
      triggers: savedTriggers,
      reminders: savedReminders,
      goals: savedGoals,
      wordFlow: savedWordFlow
    })
  }

  useEffect(() => {
    const interval = setInterval(loadEntries, 2000)
    return () => clearInterval(interval)
  }, [])

  const totalEntries = entries.moods.length + entries.journals.length + entries.triggers.length + (entries.goals?.length || 0) + entries.wordFlow.length

  return (
    <div className="summary-page">
      <div className="page-header">
        <h1>✅ Wellness Summary</h1>
        <p>Your mental health journey at a glance</p>
      </div>

      <div className="summary-content">
        <div className="summary-card">
          <h2>Recent Activity</h2>
          <div className="overview-stats">
            <div className="stat">
              <span className="stat-label">Mood Logs</span>
              <span className="stat-value">{entries.moods.length}</span>
            </div>
            <div className="stat">
              <span className="stat-label">Journal Entries</span>
              <span className="stat-value">{entries.journals.length}</span>
            </div>
            <div className="stat">
              <span className="stat-label">Goals</span>
              <span className="stat-value">{entries.goals?.length || 0}</span>
            </div>
            <div className="stat">
              <span className="stat-label">Word Flow</span>
              <span className="stat-value">{entries.wordFlow?.length || 0}</span>
            </div>
            <div className="stat">
              <span className="stat-label">Triggers Identified</span>
              <span className="stat-value">{entries.triggers.length}</span>
            </div>
          </div>
        </div>

        {entries.moods.length > 0 && (
          <div className="summary-card">
            <h2>🎭 Recent Moods</h2>
            <div className="recent-entries">
              {entries.moods.slice(0, 5).map((mood, idx) => (
                <div key={idx} className="entry-item">
                  <span className="entry-emoji">{mood.emoji}</span>
                  <div className="entry-info">
                    <span className="entry-title">{mood.moodLabel}</span>
                    <span className="entry-meta">
                      Stress: {mood.stress_level}/10 • {mood.date}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {entries.journals.length > 0 && (
          <div className="summary-card">
            <h2>📔 Recent Journals</h2>
            <div className="recent-entries">
              {entries.journals.slice(0, 3).map((journal, idx) => (
                <div key={idx} className="entry-item journal-item">
                  <div className="entry-info">
                    <span className="entry-title">{journal.title}</span>
                    <span className="entry-preview">
                      {journal.content.substring(0, 50)}...
                    </span>
                    <span className="entry-meta">{journal.date}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {entries.triggers.length > 0 && (
          <div className="summary-card">
            <h2>🎪 Recent Triggers</h2>
            <div className="recent-entries">
              {entries.triggers.slice(0, 3).map((trigger, idx) => (
                <div key={idx} className="entry-item trigger-item">
                  <div className="entry-info">
                    <span className="entry-title">{trigger.name}</span>
                    <span className="entry-meta">
                      {trigger.type} • Impact: {trigger.impact}/10 • {trigger.date}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {totalEntries === 0 && (
          <div className="empty-state">
            <p>No entries yet. Start by:</p>
            <ul>
              <li>📝 Logging your mood in Daily Check-In</li>
              <li>📔 Writing a journal entry</li>
              <li>🎪 Identifying triggers</li>
              <li>🔔 Setting reminders</li>
            </ul>
          </div>
        )}

        <div className="summary-card tips-card">
          <h2>💡 Wellness Tips</h2>
          <div className="tips-list">
            <div className="tip-item">
              <span className="tip-icon">🌙</span>
              <div className="tip-content">
                <h4>Sleep Quality</h4>
                <p>Aim for 7-9 hours of sleep for better mood regulation.</p>
              </div>
            </div>
            <div className="tip-item">
              <span className="tip-icon">🚶</span>
              <div className="tip-content">
                <h4>Physical Activity</h4>
                <p>Even a 10-minute walk can improve your mood!</p>
              </div>
            </div>
            <div className="tip-item">
              <span className="tip-icon">🧘</span>
              <div className="tip-content">
                <h4>Mindfulness</h4>
                <p>Try deep breathing when feeling stressed.</p>
              </div>
            </div>
            <div className="tip-item">
              <span className="tip-icon">👥</span>
              <div className="tip-content">
                <h4>Social Connection</h4>
                <p>Connect with someone you trust today.</p>
              </div>
            </div>
          </div>
        </div>

        <div className="summary-card">
          <h2>📊 Progress</h2>
          <div className="achievement-badges">
            <div className="badge">
              <span className="badge-icon">🌱</span>
              <span className="badge-title">Getting Started</span>
              <span className="badge-desc">{totalEntries} entries tracked</span>
            </div>
            {entries.moods.length >= 7 && (
              <div className="badge">
                <span className="badge-icon">🔥</span>
                <span className="badge-title">Week Warrior</span>
                <span className="badge-desc">7 days logged</span>
              </div>
            )}
            {entries.journals.length >= 5 && (
              <div className="badge">
                <span className="badge-icon">📝</span>
                <span className="badge-title">Journaler</span>
                <span className="badge-desc">5+ entries</span>
              </div>
            )}
            {entries.triggers.length >= 3 && (
              <div className="badge">
                <span className="badge-icon">🔍</span>
                <span className="badge-title">Self-Aware</span>
                <span className="badge-desc">3+ triggers</span>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

export default SummaryPage