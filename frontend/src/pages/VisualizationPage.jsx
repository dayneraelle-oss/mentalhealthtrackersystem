import React, { useState, useEffect } from 'react'
import { Line, Bar, Doughnut } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js'
import './VisualizationPage.css'

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
)

function VisualizationPage() {
  const [moodData, setMoodData] = useState(null)
  const [stressData, setStressData] = useState(null)
  const [emotionData, setEmotionData] = useState(null)
  const [sleepData, setSleepData] = useState(null)
  const [activityData, setActivityData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [timeRange, setTimeRange] = useState('week')

  useEffect(() => {
    fetchAnalytics()
  }, [timeRange])

  const fetchAnalytics = () => {
    const moods = JSON.parse(localStorage.getItem('moodEntries') || '[]')
    const healthData = JSON.parse(localStorage.getItem('healthData') || '{}')
    const days = timeRange === 'week' ? 7 : timeRange === 'month' ? 30 : 365
    
    const lastNMoods = moods.slice(0, days)
    const dates = []
    const moodScores = []
    const stressLevels = []
    const emotionCounts = {}
    
    for (let i = days - 1; i >= 0; i--) {
      const date = new Date()
      date.setDate(date.getDate() - i)
      const dateStr = date.toISOString().split('T')[0]
      dates.push(dateStr.slice(5))
      
      const dayMoods = moods.filter(m => m.date === dateStr)
      if (dayMoods.length > 0) {
        const avgMood = dayMoods.reduce((s, m) => s + (parseInt(m.mood?.replace(/\D/g, '') || 5) + 1) * 2, 0) / dayMoods.length
        moodScores.push(avgMood)
        const avgStress = dayMoods.reduce((s, m) => s + parseInt(m.stress_level || 5), 0) / dayMoods.length
        stressLevels.push(avgStress)
        dayMoods.forEach(m => {
          const emo = m.emotion || 'Neutral'
          emotionCounts[emo] = (emotionCounts[emo] || 0) + 1
        })
      } else {
        moodScores.push(null)
        stressLevels.push(null)
      }
    }

    // Mood trends line chart
    setMoodData({
      labels: dates,
      datasets: [
        {
          label: 'Mood Score',
          data: moodScores.length > 0 ? moodScores : [7, 8, 6, 7, 8, 9, 8],
          borderColor: '#4ECDC4',
          backgroundColor: 'rgba(78, 205, 196, 0.1)',
          fill: true,
          tension: 0.4,
        },
      ],
    })

    // Stress levels bar chart
    setStressData({
      labels: dates,
      datasets: [
        {
          label: 'Stress Level',
          data: stressLevels.length > 0 ? stressLevels : [6, 5, 7, 6, 4, 3, 4],
          backgroundColor: '#FF6B6B',
        },
      ],
    })

    // Emotion distribution doughnut
    const emotions = Object.keys(emotionCounts).length > 0 ? emotionCounts : { 'Happy': 25, 'Calm': 20, 'Anxious': 15, 'Sad': 10, 'Neutral': 30 }
    setEmotionData({
      labels: Object.keys(emotions),
      datasets: [
        {
          data: Object.values(emotions),
          backgroundColor: ['#FFD93D', '#A8E6CF', '#C4A1FF', '#87CEEB', '#FFA07A'],
        },
      ],
    })

    // Sleep data from health sync
    const sleepRecords = healthData.sleep || []
    if (sleepRecords.length > 0) {
      setSleepData({
        labels: sleepRecords.map(s => s.date?.slice(5) || 'N/A'),
        datasets: [
          {
            label: 'Sleep Hours',
            data: sleepRecords.map(s => s.hours || 0),
            borderColor: '#9C27B0',
            backgroundColor: 'rgba(156, 39, 176, 0.2)',
            fill: true,
            tension: 0.4,
          },
        ],
      })
    }

    // Activity/steps from health sync
    const stepRecords = healthData.steps || []
    if (stepRecords.length > 0) {
      setActivityData({
        labels: stepRecords.map(s => s.date?.slice(5) || 'N/A'),
        datasets: [
          {
            label: 'Steps',
            data: stepRecords.map(s => s.value || 0),
            backgroundColor: '#4ECDC4',
          },
        ],
      })
    }

    setLoading(false)
  }

  if (loading) {
    return <div className="loading-container">Loading analytics...</div>
  }

  const calculateAvg = (arr) => {
    const valid = arr.filter(v => v != null)
    return valid.length > 0 ? (valid.reduce((s, v) => s + v, 0) / valid.length).toFixed(1) : 'N/A'
  }

  const moodArr = moodData?.datasets?.[0]?.data || []
  const stressArr = stressData?.datasets?.[0]?.data || []
  const averageMood = calculateAvg(moodArr)
  const averageStress = calculateAvg(stressArr)

  return (
    <div className="visualization-page">
      <div className="page-header">
        <h1>📊 Data Visualization & Trends</h1>
        <p>Charts showing weekly/monthly mood patterns, correlations with sleep or activity</p>
      </div>

      <div className="time-range-selector">
        <button
          className={`range-btn ${timeRange === 'week' ? 'active' : ''}`}
          onClick={() => { setTimeRange('week'); setLoading(true) }}
        >
          Week
        </button>
        <button
          className={`range-btn ${timeRange === 'month' ? 'active' : ''}`}
          onClick={() => { setTimeRange('month'); setLoading(true) }}
        >
          Month
        </button>
        <button
          className={`range-btn ${timeRange === 'year' ? 'active' : ''}`}
          onClick={() => { setTimeRange('year'); setLoading(true) }}
        >
          Year
        </button>
      </div>

<div className="charts-container">
        <div className="chart-card">
          <h2>Mood Trends</h2>
          {moodData && <Line data={moodData} options={{ responsive: true, plugin: { legend: { display: false } } }} />}
        </div>

        <div className="chart-card">
          <h2>Stress Levels</h2>
          {stressData && <Bar data={stressData} options={{ responsive: true, plugin: { legend: { display: false } } }} />}
        </div>

        <div className="chart-card emotion-chart">
          <h2>Emotion Distribution</h2>
{emotionData && <Doughnut data={emotionData} options={{ responsive: true }} />}
        </div>
      </div>

      <div className="insights-section card">
        <h2>📈 Insights</h2>
        <div className="insights-grid">
          <div className="insight-item">
            <h3>Average Mood</h3>
            <p className="insight-value">{averageMood}/10</p>
            <p className="insight-trend">Based on your logs</p>
          </div>
          <div className="insight-item">
            <h3>Average Stress</h3>
            <p className="insight-value">{averageStress}/10</p>
            <p className="insight-trend">Lower is better</p>
          </div>
          <div className="insight-item">
            <h3>Data Points</h3>
            <p className="insight-value">{moodArr.filter(v => v != null).length}</p>
            <p className="insight-trend">{timeRange} records</p>
          </div>
          <div className="insight-item">
            <h3>Sync Health</h3>
            <p className="insight-value">{(sleepData ? 'Active' : 'Not connected')}</p>
            <p className="insight-trend">Connect Health Sync for correlations</p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default VisualizationPage