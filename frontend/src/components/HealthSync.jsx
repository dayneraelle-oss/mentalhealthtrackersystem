import React, { useState, useEffect } from 'react'
import { playSound } from '../services/notifications'
import './HealthSync.css'

function HealthSync() {
  const [connectedApps, setConnectedApps] = useState(() => {
    const saved = localStorage.getItem('healthApps')
    return saved ? JSON.parse(saved) : []
  })
  const [syncing, setSyncing] = useState(false)
  const [healthData, setHealthData] = useState(() => {
    const saved = localStorage.getItem('healthData')
    return saved ? JSON.parse(saved) : { steps: [], heartRate: [], sleep: [] }
  })

  const apps = [
    { id: 'fitbit', name: 'Fitbit', icon: '📱', color: '#00B0B9' },
    { id: 'apple', name: 'Apple Health', icon: '🍎', color: '#FF2D55' },
    { id: 'google', name: 'Google Fit', icon: '📊', color: '#4285F4' },
    { id: 'samsung', name: 'Samsung Health', icon: '📱', color: '#15C9EA' },
    { id: 'garmin', name: 'Garmin', icon: '🧭', color: '#007CC3' },
  ]

  useEffect(() => {
    localStorage.setItem('healthApps', JSON.stringify(connectedApps))
  }, [connectedApps])

  useEffect(() => {
    localStorage.setItem('healthData', JSON.stringify(healthData))
  }, [healthData])

  const connectApp = (appId) => {
    if (!connectedApps.includes(appId)) {
      setConnectedApps([...connectedApps, appId])
      playSound('success')
    }
  }

  const disconnectApp = (appId) => {
    setConnectedApps(connectedApps.filter(id => id !== appId))
  }

  const syncData = async () => {
    setSyncing(true)
    playSound('click')

    const today = new Date().toISOString().split('T')[0]
    
    await new Promise(resolve => setTimeout(resolve, 2000))

    const mockData = {
      steps: [
        { date: today, value: Math.floor(Math.random() * 5000) + 3000 },
        { date: new Date(Date.now() - 86400000).toISOString().split('T')[0], value: Math.floor(Math.random() * 5000) + 3000 },
        { date: new Date(Date.now() - 172800000).toISOString().split('T')[0], value: Math.floor(Math.random() * 5000) + 3000 },
      ],
      heartRate: [
        { date: today, value: Math.floor(Math.random() * 20) + 65 },
        { date: new Date(Date.now() - 86400000).toISOString().split('T')[0], value: Math.floor(Math.random() * 20) + 65 },
      ],
      sleep: [
        { date: today, hours: Math.random() * 3 + 6, quality: 'good' },
        { date: new Date(Date.now() - 86400000).toISOString().split('T')[0], hours: Math.random() * 3 + 6, quality: 'good' },
      ],
    }

    setHealthData(mockData)
    setSyncing(false)
    playSound('success')
  }

  const totalSteps = healthData.steps.reduce((sum, s) => sum + s.value, 0)
  const avgHeartRate = healthData.heartRate.length > 0 
    ? Math.round(healthData.heartRate.reduce((sum, h) => sum + h.value, 0) / healthData.heartRate.length)
    : 0
  const avgSleep = healthData.sleep.length > 0
    ? (healthData.sleep.reduce((sum, s) => sum + s.hours, 0) / healthData.sleep.length).toFixed(1)
    : 0

  return (
    <div className="health-sync">
      <h2>⌚ Wearable & Health App Sync</h2>

      <div className="apps-section">
        <h3>Connect Your Apps</h3>
        <div className="apps-grid">
          {apps.map(app => (
            <div 
              key={app.id} 
              className={`app-card ${connectedApps.includes(app.id) ? 'connected' : ''}`}
              style={{ borderColor: connectedApps.includes(app.id) ? app.color : '#E0E0E0' }}
            >
              <span className="app-icon">{app.icon}</span>
              <span className="app-name">{app.name}</span>
              {connectedApps.includes(app.id) ? (
                <button 
                  className="connect-btn connected"
                  onClick={() => disconnectApp(app.id)}
                >
                  ✓ Connected
                </button>
              ) : (
                <button 
                  className="connect-btn"
                  onClick={() => connectApp(app.id)}
                >
                  Connect
                </button>
              )}
            </div>
          ))}
        </div>
      </div>

      {connectedApps.length > 0 && (
        <div className="sync-section">
          <div className="sync-header">
            <h3>🔄 Sync Data</h3>
            <button 
              className="sync-btn"
              onClick={syncData}
              disabled={syncing}
            >
              {syncing ? 'Syncing...' : 'Sync Now'}
            </button>
          </div>

          <div className="health-stats">
            <div className="health-stat">
              <span className="stat-icon">👟</span>
              <span className="stat-value">{totalSteps.toLocaleString()}</span>
              <span className="stat-label">Total Steps (3 days)</span>
            </div>
            <div className="health-stat">
              <span className="stat-icon">❤️</span>
              <span className="stat-value">{avgHeartRate}</span>
              <span className="stat-label">Avg Heart Rate</span>
            </div>
            <div className="health-stat">
              <span className="stat-icon">😴</span>
              <span className="stat-value">{avgSleep}h</span>
              <span className="stat-label">Avg Sleep</span>
            </div>
          </div>

          {healthData.steps.length > 0 && (
            <div className="data-chart">
              <h4>Recent Steps</h4>
              <div className="chart-bars">
                {healthData.steps.slice(0, 7).map((day, idx) => (
                  <div key={idx} className="bar-container">
                    <div 
                      className="bar" 
                      style={{ height: `${Math.min((day.value / 10000) * 100, 100)}%` }}
                    />
                    <span className="bar-label">{day.date.slice(5)}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}

      {connectedApps.length === 0 && (
        <div className="empty-state">
          <p>Connect a health app to sync your data</p>
        </div>
      )}
    </div>
  )
}

export default HealthSync