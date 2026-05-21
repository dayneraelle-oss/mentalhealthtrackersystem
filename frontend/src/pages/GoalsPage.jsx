import React, { useState, useEffect } from 'react'
import Goals from '../components/Goals'
import { moodService } from '../services/moodService'
import './GoalsPage.css'

function GoalsPage() {
  const [goals, setGoals] = useState([])
  const [filter, setFilter] = useState('active')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchGoals()
  }, [])

  const fetchGoals = async () => {
    try {
      setLoading(true)
      const data = await moodService.getGoals()
      setGoals(data)
    } catch (error) {
      console.error('Failed to fetch goals:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleGoalSubmit = (newGoal) => {
    setGoals([newGoal, ...goals])
  }

  const filteredGoals = filter === 'all' 
    ? goals 
    : goals.filter(g => g.status === filter)

  const stats = {
    total: goals.length,
    active: goals.filter(g => g.status === 'active').length,
    completed: goals.filter(g => g.status === 'completed').length,
  }

  return (
    <div className="goals-page">
      <div className="page-header">
        <h1>🎯 Goals</h1>
        <p>Set and track your personal goals</p>
      </div>

      <div className="goals-stats">
        <div className="stat-card">
          <span className="stat-number">{stats.total}</span>
          <span className="stat-label">Total Goals</span>
        </div>
        <div className="stat-card">
          <span className="stat-number">{stats.active}</span>
          <span className="stat-label">Active</span>
        </div>
        <div className="stat-card">
          <span className="stat-number">{stats.completed}</span>
          <span className="stat-label">Completed</span>
        </div>
      </div>

      <div className="page-content">
        <Goals onGoalSubmit={handleGoalSubmit} />

        <div className="goals-section card">
          <h2>My Targets</h2>
          
          <div className="filter-buttons">
            <button
              className={`filter-btn ${filter === 'active' ? 'active' : ''}`}
              onClick={() => setFilter('active')}
            >
              Active
            </button>
            <button
              className={`filter-btn ${filter === 'completed' ? 'active' : ''}`}
              onClick={() => setFilter('completed')}
            >
              Completed
            </button>
            <button
              className={`filter-btn ${filter === 'all' ? 'active' : ''}`}
              onClick={() => setFilter('all')}
            >
              All
            </button>
          </div>

          {loading ? (
            <p className="loading">Loading goals...</p>
          ) : filteredGoals.length === 0 ? (
            <p className="empty-message">No goals in this category.</p>
          ) : (
            <div className="goals-list">
              {filteredGoals.map((goal, idx) => (
                <div key={idx} className={`goal-item ${goal.status}`}>
                  <span className="goal-status">
                    {goal.status === 'completed' ? '✓' : '○'}
                  </span>
                  <div className="goal-info">
                    <h4>{goal.title}</h4>
                    {goal.deadline && (
                      <p className="goal-deadline">📅 Due: {goal.deadline}</p>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default GoalsPage