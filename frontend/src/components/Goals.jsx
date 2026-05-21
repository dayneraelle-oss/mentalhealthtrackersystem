import React, { useState, useEffect } from 'react'
import { requestNotificationPermission, scheduleGoalReminder } from '../services/notifications'
import './Goals.css'

function Goals({ onGoalSubmit }) {
  const [goals, setGoals] = useState(() => {
    const saved = localStorage.getItem('goals')
    return saved ? JSON.parse(saved) : []
  })
  const [newGoal, setNewGoal] = useState('')
  const [category, setCategory] = useState('health')
  const [deadline, setDeadline] = useState('')
  const [reminderEnabled, setReminderEnabled] = useState(true)
  const [reminderTime, setReminderTime] = useState('09:00')
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    localStorage.setItem('goals', JSON.stringify(goals))
  }, [goals])

  useEffect(() => {
    requestNotificationPermission()
  }, [])

  const categories = [
    { id: 'health', label: '🏃 Health & Fitness', color: '#FF6B6B' },
    { id: 'mental', label: '🧠 Mental Health', color: '#4ECDC4' },
    { id: 'personal', label: '🎯 Personal Growth', color: '#FFE66D' },
    { id: 'social', label: '👥 Social', color: '#95E1D3' },
    { id: 'career', label: '💼 Career', color: '#A8E6CF' },
  ]

  const handleAddGoal = async (e) => {
    e.preventDefault()

    if (!newGoal.trim()) {
      alert('Please enter a goal')
      return
    }

    setLoading(true)
    try {
      const goalData = {
        id: Date.now(),
        title: newGoal,
        category,
        deadline,
        reminderEnabled,
        reminderTime,
        status: 'active',
        created_at: new Date().toISOString(),
      }

      if (reminderEnabled && deadline) {
        scheduleGoalReminder(goalData.title, deadline, reminderTime)
      }

      const updatedGoals = [...goals, goalData]
      setGoals(updatedGoals)
      
      if (onGoalSubmit) {
        onGoalSubmit(goalData)
      }

      setNewGoal('')
      setDeadline('')
    } catch (error) {
      console.error('Failed to add goal:', error)
      alert('Failed to add goal. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleCompleteGoal = async (index) => {
    const updatedGoals = [...goals]
    updatedGoals[index].status = 'completed'
    setGoals(updatedGoals)
  }

  return (
    <div className="goals card">
      <h2>🎯 My Targets</h2>

      <form onSubmit={handleAddGoal} className="goals-form">
        <div className="form-group">
          <input
            type="text"
            value={newGoal}
            onChange={(e) => setNewGoal(e.target.value)}
            placeholder="What's your goal?"
            className="goal-input"
          />
        </div>

        <div className="form-row">
          <select
            value={category}
            onChange={(e) => setCategory(e.target.value)}
            className="category-select"
          >
            {categories.map((cat) => (
              <option key={cat.id} value={cat.id}>
                {cat.label}
              </option>
            ))}
          </select>

          <input
            type="date"
            value={deadline}
            onChange={(e) => setDeadline(e.target.value)}
            className="deadline-input"
          />
        </div>

        <div className="form-row reminder-row">
          <label className="reminder-toggle">
            <input
              type="checkbox"
              checked={reminderEnabled}
              onChange={(e) => setReminderEnabled(e.target.checked)}
            />
            <span>🔔 Enable Reminder</span>
          </label>
          {reminderEnabled && (
            <input
              type="time"
              value={reminderTime}
              onChange={(e) => setReminderTime(e.target.value)}
              className="reminder-time"
            />
          )}
        </div>

        <button 
          type="submit" 
          className="submit-btn"
          disabled={loading}
        >
          {loading ? 'Adding...' : '➕ Add'}
        </button>
      </form>

      <div className="goals-list">
        {goals.length === 0 ? (
          <p className="empty-message">No goals yet. Add one to get started!</p>
        ) : (
          goals.map((goal, idx) => (
            <div key={idx} className={`goal-item ${goal.status}`}>
              <div className="goal-content">
                <h4>{goal.title}</h4>
                <p className="goal-meta">
                  <span className="goal-category">{goal.category}</span>
                  {goal.deadline && <span className="goal-deadline">📅 {goal.deadline}</span>}
                </p>
              </div>
              {goal.status !== 'completed' && (
                <button
                  className="complete-btn"
                  onClick={() => handleCompleteGoal(idx)}
                >
                  ✓
                </button>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  )
}

export default Goals