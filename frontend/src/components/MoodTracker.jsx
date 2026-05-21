import React, { useState } from 'react'
import { playSound, requestNotificationPermission, showNotification } from '../services/notifications'
import './MoodTracker.css'

function MoodTracker() {
  const [selectedMood, setSelectedMood] = useState(null)
  const [stress, setStress] = useState(5)
  const [emotion, setEmotion] = useState('')
  const [notes, setNotes] = useState('')
  const [loggedMoods, setLoggedMoods] = useState([])
  const [successMsg, setSuccessMsg] = useState('')

  const moods = [
    { id: '😊', emoji: '😊', label: 'Happy', color: '#FFD93D' },
    { id: '😄', emoji: '😄', label: 'Joyful', color: '#FFE66D' },
    { id: '😐', emoji: '😐', label: 'Neutral', color: '#A8E6CF' },
    { id: '😔', emoji: '😔', label: 'Sad', color: '#87CEEB' },
    { id: '😢', emoji: '😢', label: 'Crying', color: '#6B9BD2' },
    { id: '😠', emoji: '😠', label: 'Angry', color: '#FF6B6B' },
    { id: '😰', emoji: '😰', label: 'Anxious', color: '#C4A1FF' },
    { id: '😤', emoji: '😤', label: 'Frustrated', color: '#FFA07A' },
    { id: '😴', emoji: '😴', label: 'Tired', color: '#B8B8B8' },
    { id: '🤔', emoji: '🤔', label: 'Thoughtful', color: '#98D8C8' },
    { id: '😎', emoji: '😎', label: 'Confident', color: '#4ECDC4' },
    { id: '🥰', emoji: '🥰', label: 'Loved', color: '#FF69B4' },
  ]

  const emotions = [
    'Happy', 'Joyful', 'Calm', 'Grateful', 'Confident', 'Motivated',
    'Sad', 'Anxious', 'Frustrated', 'Lonely', 'Overwhelmed', 'Ashamed',
    'Hopeful', 'Angry', 'Peaceful', 'Proud', 'Stressed', 'Tired',
    'Content', 'Bored', 'Jealous', 'Guilty', 'Relieved', 'Nervous',
    'Surprised', 'Disappointed', 'Hopeless', 'Relaxed', 'Energetic', 'Moody'
  ]

  const handleSubmit = (e) => {
    e.preventDefault()
    
    if (!selectedMood) {
      alert('Please select a mood')
      return
    }

    const newId = Math.max(...loggedMoods.map(m => m.id), 0) + 1
    const today = new Date().toISOString().split('T')[0]
    
    const moodEntry = {
      id: newId,
      mood: selectedMood,
      moodLabel: moods.find(m => m.id === selectedMood)?.label,
      emoji: moods.find(m => m.id === selectedMood)?.emoji,
      stress_level: stress,
      emotion: emotion,
      notes: notes,
      date: today,
      timestamp: new Date().toISOString()
    }

    setLoggedMoods([moodEntry, ...loggedMoods])
    
    // Save to localStorage
    const existingMoods = JSON.parse(localStorage.getItem('moodEntries') || '[]')
    localStorage.setItem('moodEntries', JSON.stringify([moodEntry, ...existingMoods]))
    
    // Play success sound
    playSound('success')
    
    // Show notification
    showNotification('Mood Logged', `You marked: ${moodEntry.moodLabel}`)
    
    // Show success message
    setSuccessMsg('Mood logged successfully!')
    setTimeout(() => setSuccessMsg(''), 3000)

    // Reset form
    setSelectedMood(null)
    setStress(5)
    setEmotion('')
    setNotes('')
  }

  return (
    <div className="mood-tracker">
      <h2>🎭 Mood & Emotion Tracking</h2>
      <form onSubmit={handleSubmit}>
        <div className="mood-selection">
          <label>How are you feeling?</label>
          <div className="mood-buttons">
            {moods.map((mood) => (
              <button
                key={mood.id}
                type="button"
                className={`mood-btn ${selectedMood === mood.id ? 'selected' : ''}`}
                style={{
                  borderColor: mood.color,
                  backgroundColor: selectedMood === mood.id ? mood.color + '30' : 'transparent',
                }}
                onClick={() => setSelectedMood(mood.id)}
              >
                <span className="mood-emoji">{mood.emoji}</span>
                <span className="mood-label">{mood.label}</span>
              </button>
            ))}
          </div>
        </div>

        <div className="form-group">
          <label>Stress Level: {stress}/10</label>
          <input
            type="range"
            min="1"
            max="10"
            value={stress}
            onChange={(e) => setStress(parseInt(e.target.value))}
            className="stress-slider"
          />
          <div className="stress-labels">
            <span>Low</span>
            <span>Moderate</span>
            <span>High</span>
          </div>
        </div>

        <div className="form-group">
          <label>Specific Emotion</label>
          <select
            value={emotion}
            onChange={(e) => setEmotion(e.target.value)}
            className="emotion-select"
          >
            <option value="">Select an emotion...</option>
            {emotions.map((e) => (
              <option key={e} value={e}>{e}</option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label>Notes</label>
          <textarea
            value={notes}
            onChange={(e) => setNotes(e.target.value)}
            placeholder="What's on your mind? (Optional)"
            className="notes-textarea"
          />
        </div>

        <button type="submit" className="submit-btn">
          ✓ Log Mood
        </button>
      </form>

      {successMsg && (
        <div className="success-message">{successMsg}</div>
      )}

      {loggedMoods.length > 0 && (
        <div className="mood-history">
          <h3>Recent Mood Log</h3>
          {loggedMoods.slice(0, 5).map(entry => (
            <div key={entry.id} className="mood-entry">
              <span className="entry-emoji">{entry.emoji}</span>
              <span className="entry-details">
                <strong>{entry.moodLabel}</strong>
                {entry.emotion && ` • ${entry.emotion}`}
                <br/>
                <small>Stress: {entry.stress_level}/10 • {entry.date}</small>
              </span>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default MoodTracker