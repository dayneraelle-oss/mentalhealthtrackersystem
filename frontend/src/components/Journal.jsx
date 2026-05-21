import React, { useState } from 'react'
import './Journal.css'

function Journal() {
  const [entries, setEntries] = useState([
    { id: 1, title: 'Morning Thoughts', content: 'Felt calm during meditation today. Ready for the week ahead.', mood: '😊', category: 'reflection', date: '2024-01-15' },
    { id: 2, title: 'Stress Management', content: 'Work was overwhelming but I took breaks and practiced breathing exercises.', mood: '😰', category: 'challenge', date: '2024-01-14' },
  ])
  const [title, setTitle] = useState('')
  const [content, setContent] = useState('')
  const [mood, setMood] = useState('')
  const [category, setCategory] = useState('reflection')
  const [showForm, setShowForm] = useState(false)
  const [filter, setFilter] = useState('all')
  const [editingId, setEditingId] = useState(null)
  const [editTitle, setEditTitle] = useState('')
  const [editContent, setEditContent] = useState('')
  const [editMood, setEditMood] = useState('')
  const [editCategory, setEditCategory] = useState('')

  const prompts = [
    'What made you smile today?',
    'What challenges did you face?',
    'What are you grateful for?',
    'How did you handle stress?',
    'What did you learn about yourself?',
    'What are you looking forward to?',
    'What could have gone better?',
    'What are you proud of?',
  ]

  const categories = [
    { id: 'reflection', label: '💭 Reflection', color: '#4ECDC4' },
    { id: 'gratitude', label: '🙏 Gratitude', color: '#FFE66D' },
    { id: 'challenge', label: '⚡ Challenge', color: '#FF6B6B' },
    { id: 'achievement', label: '🏆 Achievement', color: '#A8E6CF' },
    { id: 'goal', label: '🎯 Goal', color: '#C4A1FF' },
  ]

  const moods = [
    { id: '😊', label: 'Happy' },
    { id: '😄', label: 'Joyful' },
    { id: '😐', label: 'Neutral' },
    { id: '😔', label: 'Sad' },
    { id: '😠', label: 'Angry' },
    { id: '😰', label: 'Anxious' },
    { id: '🥰', label: 'Loved' },
    { id: '😌', label: 'Calm' },
  ]

  const handleSubmit = (e) => {
    e.preventDefault()
    if (!title.trim() || !content.trim()) return

    const newId = Math.max(...entries.map(e => e.id), 0) + 1
    const today = new Date().toISOString().split('T')[0]
    
    setEntries([...entries, {
      id: newId,
      title,
      content,
      mood: mood || '😐',
      category,
      date: today
    }])
    
    // Save to localStorage
    const newEntry = { id: newId, title, content, mood: mood || '😐', category, date: today }
    const existingJournals = JSON.parse(localStorage.getItem('journalEntries') || '[]')
    localStorage.setItem('journalEntries', JSON.stringify([...existingJournals, newEntry]))
    
    setTitle('')
    setContent('')
    setMood('')
    setCategory('reflection')
    setShowForm(false)
  }

  const handleDelete = (id) => {
    setEntries(entries.filter(e => e.id !== id))
    
    // Update localStorage
    const existingJournals = JSON.parse(localStorage.getItem('journalEntries') || '[]')
    const filtered = existingJournals.filter(e => e.id !== id)
    localStorage.setItem('journalEntries', JSON.stringify(filtered))
  }

  const startEdit = (entry) => {
    setEditingId(entry.id)
    setEditTitle(entry.title)
    setEditContent(entry.content)
    setEditMood(entry.mood)
    setEditCategory(entry.category)
  }

  const saveEdit = (id) => {
    const updatedEntries = entries.map(e => 
      e.id === id ? {
        ...e,
        title: editTitle,
        content: editContent,
        mood: editMood,
        category: editCategory
      } : e
    )
    setEntries(updatedEntries)
    
    // Update localStorage
    const existingJournals = JSON.parse(localStorage.getItem('journalEntries') || '[]')
    const updatedJournals = existingJournals.map(e => 
      e.id === id ? {
        ...e,
        title: editTitle,
        content: editContent,
        mood: editMood,
        category: editCategory
      } : e
    )
    localStorage.setItem('journalEntries', JSON.stringify(updatedJournals))
    
    setEditingId(null)
  }

  const getFilteredEntries = () => {
    if (filter === 'all') return entries
    return entries.filter(e => e.category === filter)
  }

  return (
    <div className="journal-section">
      <div className="journal-header">
        <h2>📔 Journal & Reflection</h2>
        <button onClick={() => setShowForm(!showForm)} className="new-entry-btn">
          {showForm ? '✕ Cancel' : '➕ New Entry'}
        </button>
      </div>

      {showForm && (
        <form onSubmit={handleSubmit} className="entry-form">
          <div className="form-section">
            <input
              type="text"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="Entry title..."
              className="title-input"
            />
          </div>

          <div className="form-section">
            <label>Category:</label>
            <div className="category-buttons">
              {categories.map(cat => (
                <button
                  key={cat.id}
                  type="button"
                  className={`cat-btn ${category === cat.id ? 'selected' : ''}`}
                  style={{ '--cat-color': cat.color }}
                  onClick={() => setCategory(cat.id)}
                >
                  {cat.label}
                </button>
              ))}
            </div>
          </div>

          <div className="form-section">
            <label>How are you feeling?</label>
            <div className="mood-selector">
              {moods.map(m => (
                <button
                  key={m.id}
                  type="button"
                  className={`mood-btn ${mood === m.id ? 'selected' : ''}`}
                  onClick={() => setMood(m.id)}
                  title={m.label}
                >
                  {m.id}
                </button>
              ))}
            </div>
          </div>

          <div className="form-section">
            <label>Writing Prompts:</label>
            <div className="prompts-row">
              {prompts.slice(0, 4).map((prompt, idx) => (
                <button
                  key={idx}
                  type="button"
                  className="prompt-chip"
                  onClick={() => setContent(content + (content ? '\n' : '') + '• ' + prompt + '\n')}
                >
                  {prompt}
                </button>
              ))}
            </div>
          </div>

          <div className="form-section">
            <textarea
              value={content}
              onChange={(e) => setContent(e.target.value)}
              placeholder="Write your thoughts..."
              className="content-input"
              rows="6"
            />
          </div>

          <button type="submit" className="save-btn">
            💾 Save Entry
          </button>
        </form>
      )}

      <div className="filter-section">
        <label>Filter by:</label>
        <select value={filter} onChange={(e) => setFilter(e.target.value)}>
          <option value="all">All Entries</option>
          {categories.map(cat => (
            <option key={cat.id} value={cat.id}>{cat.label}</option>
          ))}
        </select>
      </div>

      <div className="entries-list">
        {getFilteredEntries().length === 0 ? (
          <p className="empty-message">No journal entries yet. Create one above!</p>
        ) : (
          getFilteredEntries().map(entry => (
            <div key={entry.id} className="entry-card">
              {editingId === entry.id ? (
                <div className="edit-form">
                  <input
                    type="text"
                    value={editTitle}
                    onChange={(e) => setEditTitle(e.target.value)}
                    className="edit-title-input"
                    placeholder="Title"
                  />
                  <textarea
                    value={editContent}
                    onChange={(e) => setEditContent(e.target.value)}
                    className="edit-content-input"
                    placeholder="Content"
                  />
                  <div className="edit-actions">
                    <button onClick={() => saveEdit(entry.id)} className="save-btn">
                      💾 Save
                    </button>
                    <button onClick={() => setEditingId(null)} className="cancel-btn">
                      ✕ Cancel
                    </button>
                  </div>
                </div>
              ) : (
                <>
                  <div className="entry-header">
                    <span className="entry-mood">{entry.mood}</span>
                    <h3 className="entry-title">{entry.title}</h3>
                    <span className="entry-date">{entry.date}</span>
                  </div>
                  <span className={`entry-category ${entry.category}`}>
                    {categories.find(c => c.id === entry.category)?.label}
                  </span>
                  <p className="entry-content">{entry.content}</p>
                  <div className="entry-actions">
                    <button onClick={() => startEdit(entry)} className="edit-btn">
                      ✏️ Edit
                    </button>
                    <button onClick={() => handleDelete(entry.id)} className="delete-btn">
                      🗑️ Delete
                    </button>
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

export default Journal