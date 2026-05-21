import React, { useState, useEffect } from 'react'
import { playSound, scheduleNotification } from '../services/notifications'
import './GoalsMotivation.css'

function GoalsMotivation() {
  const [goals, setGoals] = useState(() => {
    const saved = localStorage.getItem('goalsMotivation')
    return saved ? JSON.parse(saved) : []
  })
  const [activeTab, setActiveTab] = useState('goals')
  const [viewedMilestones, setViewedMilestones] = useState(() => {
    const saved = localStorage.getItem('viewedMilestones')
    return saved ? JSON.parse(saved) : []
  })

  const milestones = [
    { id: 1, name: 'First Step', icon: '🌱', description: 'Complete your first goal', requirement: 1, type: 'goals' },
    { id: 2, name: 'Goal Getter', icon: '🎯', description: 'Complete 5 goals', requirement: 5, type: 'goals' },
    { id: 3, name: 'Streak Starter', icon: '🔥', description: 'Log mood 3 days in a row', requirement: 3, type: 'streak' },
    { id: 4, name: 'Journal Writer', icon: '📝', description: 'Write 3 journal entries', requirement: 3, type: 'journal' },
    { id: 5, name: 'Mindful Master', icon: '🧘', description: 'Complete 5 interventions', requirement: 5, type: 'interventions' },
    { id: 6, name: 'Wellness Warrior', icon: '🏆', description: 'Track for 7 days', requirement: 7, type: 'streak' },
    { id: 7, name: 'Consistency King', icon: '👑', description: 'Log mood 10 days in a row', requirement: 10, type: 'streak' },
    { id: 8, name: 'Reflection Pro', icon: '💭', description: 'Write 10 journal entries', requirement: 10, type: 'journal' },
  ]

  const reminders = [
    { id: 'morning', name: 'Morning Journal', time: '07:00', enabled: true, message: 'Start your day with gratitude' },
    { id: 'noon', name: 'Hydration Reminder', time: '12:00', enabled: true, message: 'Time to drink water!' },
    { id: 'evening', name: 'Evening Reflection', time: '21:00', enabled: false, message: 'How was your day?' },
  ]

  const [customReminders, setCustomReminders] = useState(() => {
    const saved = localStorage.getItem('customReminders')
    return saved ? JSON.parse(saved) : reminders
  })

  useEffect(() => {
    localStorage.setItem('goalsMotivation', JSON.stringify(goals))
  }, [goals])

  useEffect(() => {
    localStorage.setItem('viewedMilestones', JSON.stringify(viewedMilestones))
  }, [viewedMilestones])

  useEffect(() => {
    localStorage.setItem('customReminders', JSON.stringify(customReminders))
  }, [customReminders])

  const checkMilestones = () => {
    const moods = JSON.parse(localStorage.getItem('moodEntries') || '[]')
    const journals = JSON.parse(localStorage.getItem('journalEntries') || '[]')
    const interventions = JSON.parse(localStorage.getItem('completedInterventions') || '[]')

    const newBadges = []
    milestones.forEach(m => {
      if (viewedMilestones.includes(m.id)) return

      let count = 0
      if (m.type === 'goals') count = goals.length
      if (m.type === 'streak') count = moods.length
      if (m.type === 'journal') count = journals.length
      if (m.type === 'interventions') count = interventions.length

      if (count >= m.requirement) {
        newBadges.push(m)
        setViewedMilestones([...viewedMilestones, m.id])
      }
    })

    if (newBadges.length > 0) {
      playSound('success')
      newBadges.forEach(b => {
        scheduleNotification(`🏆 Badge Earned: ${b.name}`, b.description, 1000)
      })
    }
  }

  const addGoal = (title) => {
    const newGoal = {
      id: Date.now(),
      title,
      completed: false,
      createdAt: new Date().toISOString()
    }
    setGoals([...goals, newGoal])
    playSound('success')
  }

  const toggleGoal = (id) => {
    setGoals(goals.map(g => g.id === id ? { ...g, completed: !g.completed } : g))
    checkMilestones()
    playSound('click')
  }

  const deleteGoal = (id) => {
    setGoals(goals.filter(g => g.id !== id))
  }

  const toggleReminder = (id) => {
    setCustomReminders(customReminders.map(r => 
      r.id === id ? { ...r, enabled: !r.enabled } : r
    ))
    if (customReminders.find(r => r.id === id)?.enabled) {
      playSound('click')
    }
  }

  const completedGoals = goals.filter(g => g.completed).length

  return (
    <div className="goals-motivation">
      <div className="page-header">
        <h1>🎯 Goals & Motivation</h1>
        <p>Track progress and earn badges</p>
      </div>

      <div className="tabs">
        <button 
          className={`tab ${activeTab === 'goals' ? 'active' : ''}`}
          onClick={() => setActiveTab('goals')}
        >
          My Goals
        </button>
        <button 
          className={`tab ${activeTab === 'badges' ? 'active' : ''}`}
          onClick={() => setActiveTab('badges')}
        >
          🏆 Milestones ({viewedMilestones.length}/{milestones.length})
        </button>
        <button 
          className={`tab ${activeTab === 'timeline' ? 'active' : ''}`}
          onClick={() => setActiveTab('timeline')}
        >
          📈 Timeline
        </button>
        <button 
          className={`tab ${activeTab === 'reminders' ? 'active' : ''}`}
          onClick={() => setActiveTab('reminders')}
        >
          🔔 Reminders
        </button>
      </div>

      {activeTab === 'goals' && (
        <div className="goals-list-section">
          <div className="add-goal-form">
            <input 
              type="text" 
              placeholder="Add a new goal..." 
              onKeyDown={(e) => {
                if (e.key === 'Enter' && e.target.value) {
                  addGoal(e.target.value)
                  e.target.value = ''
                }
              }}
            />
          </div>
          
          {goals.length === 0 ? (
            <p className="empty">No goals yet. Add one above!</p>
          ) : (
            <div className="goals-list">
              {goals.map(goal => (
                <div key={goal.id} className={`goal-item ${goal.completed ? 'completed' : ''}`}>
                  <button 
                    className="check-btn"
                    onClick={() => toggleGoal(goal.id)}
                  >
                    {goal.completed ? '✓' : '○'}
                  </button>
                  <span className="goal-title">{goal.title}</span>
                  <button 
                    className="delete-btn"
                    onClick={() => deleteGoal(goal.id)}
                  >
                    ×
                  </button>
                </div>
              ))}
            </div>
          )}
          
          <div className="progress-bar">
            <p>Progress: {completedGoals}/{goals.length} completed</p>
            <div className="bar">
              <div 
                className="bar-fill" 
                style={{ width: `${goals.length > 0 ? (completedGoals / goals.length) * 100 : 0}%` }}
              />
            </div>
          </div>
        </div>
      )}

      {activeTab === 'badges' && (
        <div className="badges-section">
          <div className="badges-grid">
            {milestones.map(m => (
              <div 
                key={m.id} 
                className={`badge-card ${viewedMilestones.includes(m.id) ? 'earned' : 'locked'}`}
              >
                <span className="badge-icon">{m.icon}</span>
                <span className="badge-name">{m.name}</span>
                <span className="badge-desc">{m.description}</span>
                {viewedMilestones.includes(m.id) && (
                  <span className="badge-earned">✓ Earned</span>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      {activeTab === 'timeline' && (
        <div className="timeline-section">
          <div className="timeline">
            <div className="timeline-item">
              <span className="timeline-icon">📝</span>
              <span className="timeline-text">Total Journal Entries</span>
              <span className="timeline-value">{JSON.parse(localStorage.getItem('journalEntries') || '[]').length}</span>
            </div>
            <div className="timeline-item">
              <span className="timeline-icon">🎯</span>
              <span className="timeline-text">Goals Completed</span>
              <span className="timeline-value">{completedGoals}</span>
            </div>
            <div className="timeline-item">
              <span className="timeline-icon">🧘</span>
              <span className="timeline-text">Interventions Done</span>
              <span className="timeline-value">{JSON.parse(localStorage.getItem('completedInterventions') || '[]').length}</span>
            </div>
            <div className="timeline-item">
              <span className="timeline-icon">📖</span>
              <span className="timeline-text">Word Flow Entries</span>
              <span className="timeline-value">{JSON.parse(localStorage.getItem('wordFlowEntries') || '[]').length}</span>
            </div>
            <div className="timeline-item">
              <span className="timeline-icon">🏆</span>
              <span className="timeline-text">Badges Earned</span>
              <span className="timeline-value">{viewedMilestones.length}</span>
            </div>
          </div>
        </div>
      )}

      {activeTab === 'reminders' && (
        <div className="reminders-section">
          <p className="reminder-intro">Set gentle reminders for your wellness activities</p>
          {customReminders.map(reminder => (
            <div key={reminder.id} className="reminder-item">
              <div className="reminder-info">
                <span className="reminder-name">{reminder.name}</span>
                <span className="reminder-time">⏰ {reminder.time}</span>
                <span className="reminder-message">"{reminder.message}"</span>
              </div>
              <button 
                className={`toggle-btn ${reminder.enabled ? 'active' : ''}`}
                onClick={() => toggleReminder(reminder.id)}
              >
                {reminder.enabled ? 'ON' : 'OFF'}
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default GoalsMotivation