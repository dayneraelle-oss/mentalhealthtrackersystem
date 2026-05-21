export const playSound = (type) => {
  const settings = JSON.parse(localStorage.getItem('appSettings') || '{}')
  if (settings.soundEffects === false) return

  const sounds = {
    click: () => {
      const ctx = new (window.AudioContext || window.webkitAudioContext)()
      const osc = ctx.createOscillator()
      const gain = ctx.createGain()
      osc.connect(gain)
      gain.connect(ctx.destination)
      osc.frequency.value = 800
      gain.gain.value = 0.1
      osc.start()
      gain.gain.exponentialRampToValueAtTime(0.00001, ctx.currentTime + 0.1)
      osc.stop(ctx.currentTime + 0.1)
    },
    success: () => {
      const ctx = new (window.AudioContext || window.webkitAudioContext)()
      const osc = ctx.createOscillator()
      const gain = ctx.createGain()
      osc.connect(gain)
      gain.connect(ctx.destination)
      osc.frequency.value = 523
      gain.gain.value = 0.15
      osc.start()
      setTimeout(() => {
        osc.frequency.value = 659
      }, 100)
      setTimeout(() => {
        osc.frequency.value = 784
      }, 200)
      gain.gain.exponentialRampToValueAtTime(0.00001, ctx.currentTime + 0.3)
      osc.stop(ctx.currentTime + 0.3)
    },
    error: () => {
      const ctx = new (window.AudioContext || window.webkitAudioContext)()
      const osc = ctx.createOscillator()
      const gain = ctx.createGain()
      osc.connect(gain)
      gain.connect(ctx.destination)
      osc.frequency.value = 200
      osc.type = 'sawtooth'
      gain.gain.value = 0.1
      osc.start()
      gain.gain.exponentialRampToValueAtTime(0.00001, ctx.currentTime + 0.2)
      osc.stop(ctx.currentTime + 0.2)
    },
    notification: () => {
      const ctx = new (window.AudioContext || window.webkitAudioContext)()
      const osc = ctx.createOscillator()
      const gain = ctx.createGain()
      osc.connect(gain)
      gain.connect(ctx.destination)
      osc.frequency.value = 600
      gain.gain.value = 0.1
      osc.start()
      setTimeout(() => {
        osc.frequency.value = 800
        gain.gain.value = 0.15
      }, 150)
      gain.gain.exponentialRampToValueAtTime(0.00001, ctx.currentTime + 0.3)
      osc.stop(ctx.currentTime + 0.3)
    },
    match: () => {
      const ctx = new (window.AudioContext || window.webkitAudioContext)()
      const osc = ctx.createOscillator()
      const gain = ctx.createGain()
      osc.connect(gain)
      gain.connect(ctx.destination)
      osc.frequency.value = 523
      gain.gain.value = 0.1
      osc.start()
      setTimeout(() => { osc.frequency.value = 659 }, 50)
      setTimeout(() => { osc.frequency.value = 784 }, 100)
      setTimeout(() => { osc.frequency.value = 1047 }, 150)
      gain.gain.exponentialRampToValueAtTime(0.00001, ctx.currentTime + 0.25)
      osc.stop(ctx.currentTime + 0.25)
    }
  }
  if (sounds[type]) sounds[type]()
}

export const requestNotificationPermission = async () => {
  if (!('Notification' in window)) return false
  if (Notification.permission === 'granted') return true
  const permission = await Notification.requestPermission()
  return permission === 'granted'
}

export const showNotification = async (title, options = {}) => {
  const hasPermission = await requestNotificationPermission()
  if (!hasPermission) return
  
  if (Notification.permission === 'granted') {
    new Notification(title, {
      icon: '/favicon.ico',
      badge: '/favicon.ico',
      ...options
    })
  }
}

export const scheduleNotification = (title, body, delayMs) => {
  setTimeout(() => {
    showNotification(title, { body })
    playSound('notification')
  }, delayMs)
}

export const scheduleGoalReminder = (goalTitle, deadline, reminderTime) => {
  if (!deadline || !reminderTime) return
  
  const deadlineDate = new Date(deadline)
  const today = new Date()
  
  deadlineDate.setHours(0, 0, 0, 0)
  today.setHours(0, 0, 0, 0)
  
  if (deadlineDate < today) return
  
  const reminderDate = new Date(deadline)
  const [hours, minutes] = reminderTime.split(':')
  reminderDate.setHours(parseInt(hours), parseInt(minutes), 0, 0)
  
  reminderDate.setDate(reminderDate.getDate() - 1)
  
  const now = new Date()
  const delayMs = reminderDate.getTime() - now.getTime()
  
  if (delayMs > 0) {
    scheduleNotification(
      `Goal Reminder: ${goalTitle}`,
      `Your goal "${goalTitle}" is due tomorrow!`,
      delayMs
    )
  }
}