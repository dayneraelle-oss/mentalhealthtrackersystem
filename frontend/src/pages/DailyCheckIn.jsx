import React, { useState } from 'react'
import MoodTracker from '../components/MoodTracker'
import Reminders from '../components/Reminders'
import Interventions from '../components/Interventions'
import TriggerIdentification from '../components/TriggerIdentification'
import Games from '../components/Games'
import './DailyCheckIn.css'

function DailyCheckIn() {
  const [showGames, setShowGames] = useState(false)

  const handleGameResponse = (response) => {
    setShowGames(response === 'yes')
  }

  return (
    <div className="daily-checkin">
      <div className="checkin-header">
        <h1>Daily Check-In</h1>
        <p>Take a moment to check in with yourself</p>
      </div>

      <div className="checkin-content">
        <div className="section-row">
          <div className="section reminders-section">
            <Reminders />
          </div>
          <div className="section interventions-section">
            <Interventions />
          </div>
        </div>

        <div className="section mood-section">
          <MoodTracker />
        </div>

        <div className="section-row">
          <div className="section trigger-section">
            <TriggerIdentification />
          </div>
        </div>

        <div className="games-section card">
          <h2>🎮 Engaging Anti-Stress Games?</h2>
          <p>Would you like to play some relaxing games to help with stress relief?</p>
          <div className="button-group">
            <button 
              className="yes-btn"
              onClick={() => handleGameResponse('yes')}
            >
              ✓ Yes
            </button>
            <button 
              className="no-btn"
              onClick={() => handleGameResponse('no')}
            >
              ✕ No
            </button>
          </div>
          {showGames && (
            <Games />
          )}
        </div>
      </div>
    </div>
  )
}

export default DailyCheckIn