import React, { useState, useEffect } from 'react'
import Journal from '../components/Journal'
import { moodService } from '../services/moodService'
import './JournalPage.css'

function JournalPage() {
  const [entries, setEntries] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchEntries()
  }, [])

  const fetchEntries = async () => {
    try {
      setLoading(true)
      const data = await moodService.getJournalEntries()
      setEntries(data)
    } catch (error) {
      console.error('Failed to fetch entries:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleEntrySubmit = (newEntry) => {
    setEntries([newEntry, ...entries])
  }

  return (
    <div className="journal-page">
      <div className="page-header">
        <h1>📔 Journal & Reflection</h1>
        <p>Record your thoughts and feelings</p>
      </div>

      <div className="page-content">
        <Journal onEntrySubmit={handleEntrySubmit} />

        <div className="entries-section card">
          <h2>Journal & Reflections</h2>
          {loading ? (
            <p className="loading">Loading entries...</p>
          ) : entries.length === 0 ? (
            <p className="empty-message">No entries yet. Start journaling today!</p>
          ) : (
            <div className="entries-list">
              {entries.map((entry, idx) => (
                <div key={idx} className="entry-item">
                  <div className="entry-header">
                    <h3>{entry.title}</h3>
                    <span className="entry-date">
                      📅 {new Date(entry.timestamp).toLocaleDateString()}
                    </span>
                  </div>
                  {entry.mood && <p className="entry-mood">Mood: {entry.mood}</p>}
                  <p className="entry-preview">{entry.content.substring(0, 150)}...</p>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default JournalPage