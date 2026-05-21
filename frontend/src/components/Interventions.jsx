import React, { useState, useEffect } from 'react'
import { playSound } from '../services/notifications'
import './Interventions.css'

function Interventions() {
  const [interventions, setInterventions] = useState(() => {
    const saved = localStorage.getItem('interventions')
    return saved ? JSON.parse(saved) : []
  })
  const [completed, setCompleted] = useState(() => {
    const saved = localStorage.getItem('completedInterventions')
    return saved ? JSON.parse(saved) : []
  })
  const [selectedIntervention, setSelectedIntervention] = useState(null)

  useEffect(() => {
    const saved = localStorage.getItem('interventions')
    if (!saved) {
      const defaultInterventions = [
        {
          id: 1,
          title: '🧘 Breathing Exercise',
          description: 'Try the 4-7-8 breathing technique: Inhale for 4, hold for 7, exhale for 8.',
          steps: [
            'Find a comfortable position',
            'Inhale through nose for 4 counts',
            'Hold breath for 7 counts',
            'Exhale through mouth for 8 counts',
            'Repeat 4 times'
          ],
          duration: '5 min'
        },
        {
          id: 2,
          title: '🚶 Grounding Technique',
          description: '5-4-3-2-1 technique to bring you back to the present moment.',
          steps: [
            'Identify 5 things you can see',
            'Identify 4 things you can touch',
            'Identify 3 things you can hear',
            'Identify 2 things you can smell',
            'Identify 1 thing you can taste'
          ],
          duration: '5-10 min'
        },
        {
          id: 3,
          title: '💧 Progressive Muscle Relaxation',
          description: 'Systematically tense and relax muscle groups.',
          steps: [
            'Start with your toes',
            'Tense muscles for 5 seconds',
            'Release and notice the difference',
            'Move up through your body',
            'End at your head'
          ],
          duration: '15 min'
        },
        {
          id: 4,
          title: '🎵 Mindfulness Meditation',
          description: 'Focus on the present moment without judgment.',
          steps: [
            'Find a quiet space',
            'Sit comfortably',
            'Focus on your breath',
            'When mind wanders, gently return focus',
            'Practice for 10-20 minutes'
          ],
          duration: '10-20 min'
        },
        {
          id: 5,
          title: '📝 Gratitude Journaling',
          description: 'Write down 3 things you are grateful for.',
          steps: [
            'Think of 3 positive things today',
            'Write each one down',
            'Reflect on why these matter',
            'Notice how you feel'
          ],
          duration: '10 min'
        },
        {
          id: 6,
          title: '🏃 Quick Exercise',
          description: 'Boost endorphins with brief physical activity.',
          steps: [
            'Stand up and stretch',
            'Take a short walk',
            'Do 10 jumping jacks',
            'Notice the mood shift'
          ],
          duration: '5 min'
        }
      ]
      setInterventions(defaultInterventions)
      localStorage.setItem('interventions', JSON.stringify(defaultInterventions))
    }
  }, [])

  useEffect(() => {
    localStorage.setItem('completedInterventions', JSON.stringify(completed))
  }, [completed])

  const handleStartIntervention = (intervention) => {
    setSelectedIntervention(intervention)
    playSound('click')
  }

  const handleCloseModal = () => {
    setSelectedIntervention(null)
  }

  const handleComplete = (id) => {
    setCompleted([...completed, id])
    playSound('success')
    setSelectedIntervention(null)
  }

  const isCompleted = (id) => completed.includes(id)

  return (
    <div className="interventions card">
      <h2>🌱 Coping Strategies & Support Tips</h2>

      <div className="interventions-grid">
        {interventions.map((intervention) => (
          <div key={intervention.id} className={`intervention-card ${isCompleted(intervention.id) ? 'completed' : ''}`}>
            <h3>{intervention.title}</h3>
            <p>{intervention.description}</p>
            <p className="duration">⏱️ {intervention.duration}</p>
            {isCompleted(intervention.id) ? (
              <span className="completed-badge">✓ Completed</span>
            ) : (
              <button
                className="start-btn"
                onClick={() => handleStartIntervention(intervention)}
              >
                Start Now
              </button>
            )}
          </div>
        ))}
      </div>

      {selectedIntervention && (
        <div className="intervention-modal" onClick={handleCloseModal}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <button className="close-btn" onClick={handleCloseModal}>✕</button>
            <h2>{selectedIntervention.title}</h2>
            <p className="description">{selectedIntervention.description}</p>
            <div className="steps">
              <h3>Steps:</h3>
              <ol>
                {selectedIntervention.steps.map((step, idx) => (
                  <li key={idx}>{step}</li>
                ))}
              </ol>
            </div>
            <p className="duration">⏱️ Duration: {selectedIntervention.duration}</p>
            <button className="close-btn" onClick={() => handleComplete(selectedIntervention.id)}>
              ✓ Completed
            </button>
          </div>
        </div>
      )}
    </div>
  )
}

export default Interventions