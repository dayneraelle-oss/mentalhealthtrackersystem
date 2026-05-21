import React, { useState, useEffect } from 'react'
import { playSound, showNotification, scheduleNotification } from '../services/notifications'
import './Reminders.css'

function Reminders() {
  const [reminders, setReminders] = useState(() => {
    const saved = localStorage.getItem('reminders')
    return saved ? JSON.parse(saved) : [
      { id: 1, title: 'Morning meditation', time: '07:00', frequency: 'daily', active: true },
      { id: 2, title: 'Drink water', time: '09:00', frequency: 'daily', active: true },
      { id: 3, title: 'Take a walk', time: '12:00', frequency: 'daily', active: true },
    ]
  })
  const [newReminder, setNewReminder] = useState('')
  const [reminderTime, setReminderTime] = useState('08:00')
  const [frequency, setFrequency] = useState('daily')
  const [editingId, setEditingId] = useState(null)
  const [editTitle, setEditTitle] = useState('')
  const [editTime, setEditTime] = useState('')
  const [editFrequency, setEditFrequency] = useState('')

  useEffect(() => {
    localStorage.setItem('reminders', JSON.stringify(reminders))
  }, [reminders])

  useEffect(() => {
    checkReminders()
    const interval = setInterval(checkReminders, 60000)
    return () => clearInterval(interval)
  }, [])

  const checkReminders = () => {
    const now = new Date()
    const currentTime = now.toTimeString().slice(0, 5)
    
    reminders.forEach(reminder => {
      if (!reminder.active) return
      const lastNotified = localStorage.getItem(`reminder_${reminder.id}_notified`)
      const today = now.toDateString()
      
      if (reminder.time === currentTime && lastNotified !== today) {
        showNotification('Reminder', reminder.title)
        playSound('notification')
        localStorage.setItem(`reminder_${reminder.id}_notified`, today)
      }
    })
  }

  const handleAddReminder = (e) => {
    e.preventDefault()
    if (!newReminder.trim()) return

    const newId = Math.max(...reminders.map(r => r.id), 0) + 1
    setReminders([...reminders, {
      id: newId,
      title: newReminder,
      time: reminderTime,
      frequency,
      active: true
    }])
    setNewReminder('')
  }

  const handleDelete = (id) => {
    setReminders(reminders.filter(r => r.id !== id))
  }

  const handleToggleActive = (id) => {
    setReminders(reminders.map(r => 
      r.id === id ? { ...r, active: !r.active } : r
    ))
  }

  const startEdit = (reminder) => {
    setEditingId(reminder.id)
    setEditTitle(reminder.title)
    setEditTime(reminder.time)
    setEditFrequency(reminder.frequency)
  }

  const saveEdit = () => {
    setReminders(reminders.map(r => 
      r.id === editingId ? { 
        ...r, 
        title: editTitle,
        time: editTime,
        frequency: editFrequency
      } : r
    ))
    setEditingId(null)
  }

  const cancelEdit = () => {
    setEditingId(null)
  }

  return (
    <div className="reminders-section">
      <h2>🔔 Daily Reminders</h2>

      <form onSubmit={handleAddReminder} className="reminder-form">
        <input
          type="text"
          value={newReminder}
          onChange={(e) => setNewReminder(e.target.value)}
          placeholder="Enter reminder..."
          className="reminder-input"
        />
        <div className="form-row">
          <input
            type="time"
            value={reminderTime}
            onChange={(e) => setReminderTime(e.target.value)}
            className="time-input"
          />
          <select
            value={frequency}
            onChange={(e) => setFrequency(e.target.value)}
            className="frequency-select"
          >
            <option value="daily">Daily</option>
            <option value="weekly">Weekly</option>
            <option value="monthly">Monthly</option>
          </select>
          <button type="submit" className="add-btn">➕ Add</button>
        </div>
      </form>

      <div className="reminders-list">
        {reminders.length === 0 ? (
          <p className="empty-message">No reminders set. Add one above!</p>
        ) : (
          reminders.map(reminder => (
            <div key={reminder.id} className={`reminder-item ${!reminder.active ? 'inactive' : ''}`}>
              {editingId === reminder.id ? (
                <div className="edit-form">
                  <input
                    type="text"
                    value={editTitle}
                    onChange={(e) => setEditTitle(e.target.value)}
                    className="edit-input"
                  />
                  <div className="edit-row">
                    <input
                      type="time"
                      value={editTime}
                      onChange={(e) => setEditTime(e.target.value)}
                    />
                    <select
                      value={editFrequency}
                      onChange={(e) => setEditFrequency(e.target.value)}
                    >
                      <option value="daily">Daily</option>
                      <option value="weekly">Weekly</option>
                      <option value="monthly">Monthly</option>
                    </select>
                  </div>
                  <div className="edit-actions">
                    <button onClick={saveEdit} className="save-btn">💾 Save</button>
                    <button onClick={cancelEdit} className="cancel-btn">✕ Cancel</button>
                  </div>
                </div>
              ) : (
                <>
                  <div className="reminder-content">
                    <label className="checkbox-label">
                      <input
                        type="checkbox"
                        checked={reminder.active}
                        onChange={() => handleToggleActive(reminder.id)}
                      />
                      <span className="reminder-title">{reminder.title}</span>
                    </label>
                    <p className="reminder-time">🕐 {reminder.time} • {reminder.frequency}</p>
                  </div>
                  <div className="reminder-actions">
                    <button onClick={() => startEdit(reminder)} className="edit-btn">✏️</button>
                    <button onClick={() => handleDelete(reminder.id)} className="delete-btn">🗑️</button>
                  </div>
                </>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  )
}

export default Reminders