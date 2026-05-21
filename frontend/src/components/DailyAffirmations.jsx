import React, { useState, useEffect } from 'react'
import { playSound } from '../services/notifications'
import './DailyAffirmations.css'

function DailyAffirmations() {
  const [currentQuote, setCurrentQuote] = useState(0)
  const [favorites, setFavorites] = useState(() => {
    const saved = localStorage.getItem('affirmationFavorites')
    return saved ? JSON.parse(saved) : []
  })
  const [viewedToday, setViewedToday] = useState(false)

  const affirmations = [
    { text: "I am worthy of love and respect.", category: "self-love" },
    { text: "Today I choose to be happy and grateful.", category: "gratitude" },
    { text: "I am capable of achieving my goals.", category: "motivation" },
    { text: "I release all negative thoughts and embrace positivity.", category: "positivity" },
    { text: "I am stronger than my challenges.", category: "strength" },
    { text: "Every day, I am growing and improving.", category: "growth" },
    { text: "I deserve all the good things in my life.", category: "self-worth" },
    { text: "I am at peace with who I am.", category: "peace" },
    { text: "My potential is unlimited.", category: "potential" },
    { text: "I attract abundance and joy.", category: "abundance" },
    { text: "I am in control of my emotions.", category: "emotions" },
    { text: "Today is a fresh start full of possibilities.", category: "new-beginnings" },
    { text: "I trust the journey of my life.", category: "trust" },
    { text: "I am surrounded by love and support.", category: "love" },
    { text: "My mind is calm and my heart is content.", category: "calm" },
  ]

  useEffect(() => {
    localStorage.setItem('affirmationFavorites', JSON.stringify(favorites))
  }, [favorites])

  useEffect(() => {
    const today = new Date().toDateString()
    const lastViewed = localStorage.getItem('lastAffirmationDate')
    if (lastViewed !== today) {
      const randomIndex = Math.floor(Math.random() * affirmations.length)
      setCurrentQuote(randomIndex)
      localStorage.setItem('lastAffirmationDate', today)
    }
    setViewedToday(true)
    playSound('success')
  }, [])

  const nextAffirmation = () => {
    const newIndex = Math.floor(Math.random() * affirmations.length)
    setCurrentQuote(newIndex)
    playSound('click')
  }

  const toggleFavorite = () => {
    const current = affirmations[currentQuote]
    const isFav = favorites.some(f => f.text === current.text)
    if (isFav) {
      setFavorites(favorites.filter(f => f.text !== current.text))
    } else {
      setFavorites([...favorites, current])
    }
    playSound('click')
  }

  const isFavorite = () => {
    const current = affirmations[currentQuote]
    return favorites.some(f => f.text === current.text)
  }

  return (
    <div className="affirmations-page">
      <div className="page-header">
        <h1>🌟 Daily Affirmations</h1>
        <p>Positive quotes to start your day</p>
      </div>

      <div className="affirmation-card">
        <p className="affirmation-text">"{affirmations[currentQuote].text}"</p>
        <p className="affirmation-category">{affirmations[currentQuote].category}</p>
        
        <div className="affirmation-actions">
          <button className="action-btn" onClick={nextAffirmation}>
            Next Affirmation →
          </button>
          <button 
            className={`fav-btn ${isFavorite() ? 'active' : ''}`}
            onClick={toggleFavorite}
          >
            {isFavorite() ? '❤️ Saved' : '🤍 Save'}
          </button>
        </div>
      </div>

      {favorites.length > 0 && (
        <div className="favorites-section">
          <h2>My Saved Affirmations</h2>
          <div className="favorites-list">
            {favorites.map((fav, idx) => (
              <div key={idx} className="favorite-item">
                <p>"{fav.text}"</p>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="tips-section">
        <h2>💡 How to Use Affirmations</h2>
        <ul>
          <li>Read your affirmation aloud each morning</li>
          <li>Believe in the words as you say them</li>
          <li>Visualize the positive outcome</li>
          <li>Repeat throughout the day when needed</li>
        </ul>
      </div>
    </div>
  )
}

export default DailyAffirmations