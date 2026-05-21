import React, { useState } from 'react'
import './TriggerIdentification.css'

function TriggerIdentification() {
  const [triggers, setTriggers] = useState([
    { id: 1, name: 'Work deadline', type: 'stressor', impact: 8, response: 'Took breaks', date: '2024-01-15' },
    { id: 2, name: 'Morning coffee', type: 'activity', impact: 3, response: 'Felt energized', date: '2024-01-15' },
  ])
  const [newTrigger, setNewTrigger] = useState('')
  const [triggerType, setTriggerType] = useState('stressor')
  const [impact, setImpact] = useState(5)
  const [response, setResponse] = useState('')
  const [editingId, setEditingId] = useState(null)
  const [filter, setFilter] = useState('all')

  const triggerTypes = [
    { id: 'stressor', label: '⚠️ Stressor', icon: '⚠️' },
    { id: 'activity', label: '🎯 Activity', icon: '🎯' },
    { id: 'person', label: '👥 Person', icon: '👥' },
    { id: 'environment', label: '🏠 Environment', icon: '🏠' },
    { id: 'thought', label: '💭 Thought', icon: '💭' },
    { id: 'food', label: '🍕 Food', icon: '🍕' },
    { id: 'sleep', label: '😴 Sleep', icon: '😴' },
  ]

  const handleAddTrigger = (e) => {
    e.preventDefault()
    if (!newTrigger.trim()) return

    const newId = Math.max(...triggers.map(t => t.id), 0) + 1
    const today = new Date().toISOString().split('T')[0]
    
    setTriggers([...triggers, {
      id: newId,
      name: newTrigger,
      type: triggerType,
      impact,
      response,
      date: today
    }])
    
    // Save to localStorage
    const newTriggerEntry = { id: newId, name: newTrigger, type: triggerType, impact, response, date: today }
    const existingTriggers = JSON.parse(localStorage.getItem('triggerEntries') || '[]')
    localStorage.setItem('triggerEntries', JSON.stringify([...existingTriggers, newTriggerEntry]))
    
    setNewTrigger('')
    setTriggerType('stressor')
    setImpact(5)
    setResponse('')
  }

  const handleDelete = (id) => {
    setTriggers(triggers.filter(t => t.id !== id))
    
    // Update localStorage
    const existingTriggers = JSON.parse(localStorage.getItem('triggerEntries') || '[]')
    const filtered = existingTriggers.filter(t => t.id !== id)
    localStorage.setItem('triggerEntries', JSON.stringify(filtered))
  }

  const handleToggleActive = (id) => {
    setTriggers(triggers.map(t => 
      t.id === id ? { ...t, active: !t.active } : t
    ))
  }

  const getFilteredTriggers = () => {
    if (filter === 'all') return triggers
    return triggers.filter(t => t.type === filter)
  }

  return (
    <div className="trigger-section">
      <h2>🎪 Trigger Identification</h2>
      
      <form onSubmit={handleAddTrigger} className="trigger-form">
        <input
          type="text"
          value={newTrigger}
          onChange={(e) => setNewTrigger(e.target.value)}
          placeholder="What triggered this feeling?"
          className="trigger-input"
        />

        <div className="type-selector">
          <label>Trigger Type:</label>
          <div className="type-buttons">
            {triggerTypes.map((type) => (
              <button
                key={type.id}
                type="button"
                className={`type-btn ${triggerType === type.id ? 'selected' : ''}`}
                onClick={() => setTriggerType(type.id)}
              >
                {type.icon} {type.label}
              </button>
            ))}
          </div>
        </div>

        <div className="impact-selector">
          <label>Impact: {impact}/10</label>
          <input
            type="range"
            min="1"
            max="10"
            value={impact}
            onChange={(e) => setImpact(parseInt(e.target.value))}
            className="impact-slider"
          />
        </div>

        <textarea
          value={response}
          onChange={(e) => setResponse(e.target.value)}
          placeholder="How did you respond? What helped?"
          className="response-input"
          rows="2"
        />

        <button type="submit" className="identify-btn">
          ➕ Identify Trigger
        </button>
      </form>

      <div className="filter-bar">
        <label>Filter:</label>
        <select value={filter} onChange={(e) => setFilter(e.target.value)}>
          <option value="all">All Triggers</option>
          {triggerTypes.map(t => (
            <option key={t.id} value={t.id}>{t.label}</option>
          ))}
        </select>
      </div>

      <div className="triggers-list">
        {getFilteredTriggers().length === 0 ? (
          <p className="empty-message">No triggers identified yet.</p>
        ) : (
          getFilteredTriggers().map(trigger => (
            <div key={trigger.id} className="trigger-card">
              <div className="trigger-header">
                <span className="trigger-icon">
                  {triggerTypes.find(t => t.id === trigger.type)?.icon}
                </span>
                <span className="trigger-name">{trigger.name}</span>
                <span className="trigger-date">{trigger.date}</span>
              </div>
              <div className="trigger-details">
                <span className={`impact-badge impact-${trigger.impact}`}>
                  Impact: {trigger.impact}/10
                </span>
                <span className="type-badge">{trigger.type}</span>
              </div>
              {trigger.response && (
                <p className="trigger-response">💭 {trigger.response}</p>
              )}
              <div className="trigger-actions">
                <button onClick={() => handleDelete(trigger.id)} className="delete-btn">
                  🗑️ Delete
                </button>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  )
}

export default TriggerIdentification