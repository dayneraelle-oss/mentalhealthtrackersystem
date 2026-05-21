import api from './api'

export const moodService = {
  // Mood endpoints
  logMood: async (moodData) => {
    return api.post('/moods', moodData)
  },

  getMoods: async (filters = {}) => {
    return api.get('/moods', { params: filters })
  },

  getMoodById: async (id) => {
    return api.get(`/moods/${id}`)
  },

  // Journal endpoints
  createJournalEntry: async (entryData) => {
    return api.post('/journal', entryData)
  },

  getJournalEntries: async (filters = {}) => {
    return api.get('/journal', { params: filters })
  },

  getJournalEntry: async (id) => {
    return api.get(`/journal/${id}`)
  },

  updateJournalEntry: async (id, entryData) => {
    return api.put(`/journal/${id}`, entryData)
  },

  deleteJournalEntry: async (id) => {
    return api.delete(`/journal/${id}`)
  },

  // Goals endpoints
  createGoal: async (goalData) => {
    return api.post('/goals', goalData)
  },

  getGoals: async (filters = {}) => {
    return api.get('/goals', { params: filters })
  },

  getGoalById: async (id) => {
    return api.get(`/goals/${id}`)
  },

  updateGoal: async (id, goalData) => {
    return api.put(`/goals/${id}`, goalData)
  },

  deleteGoal: async (id) => {
    return api.delete(`/goals/${id}`)
  },

  // Reminders endpoints
  createReminder: async (reminderData) => {
    return api.post('/reminders', reminderData)
  },

  getReminders: async (filters = {}) => {
    return api.get('/reminders', { params: filters })
  },

  updateReminder: async (id, reminderData) => {
    return api.put(`/reminders/${id}`, reminderData)
  },

  deleteReminder: async (id) => {
    return api.delete(`/reminders/${id}`)
  },

  // Triggers endpoints
  createTrigger: async (triggerData) => {
    return api.post('/triggers', triggerData)
  },

  getTriggers: async (filters = {}) => {
    return api.get('/triggers', { params: filters })
  },

  updateTrigger: async (id, triggerData) => {
    return api.put(`/triggers/${id}`, triggerData)
  },

  deleteTrigger: async (id) => {
    return api.delete(`/triggers/${id}`)
  },

  // Analytics endpoints
  getAnalytics: async (timeRange = 'week') => {
    return api.get('/analytics', { params: { time_range: timeRange } })
  },

  getMoodPatterns: async (filters = {}) => {
    return api.get('/analytics/patterns', { params: filters })
  },

  getEmotionalTrends: async (filters = {}) => {
    return api.get('/analytics/trends', { params: filters })
  },

  // Summary endpoints
  getSummary: async () => {
    return api.get('/summary')
  },

  getWeeklySummary: async () => {
    return api.get('/summary/weekly')
  },

  getMonthlySummary: async () => {
    return api.get('/summary/monthly')
  },
}