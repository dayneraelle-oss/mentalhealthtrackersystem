import React, { useState } from 'react'
import { GoogleLogin } from '@react-oauth/google'
import api from '../services/api'
import './Login.css'

const GOOGLE_CLIENT_ID = process.env.REACT_APP_GOOGLE_CLIENT_ID || ''

function Login({ onLogin }) {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [isRegister, setIsRegister] = useState(false)
  const [username, setUsername] = useState('')

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')

    if (!email || !password || (isRegister && !username)) {
      setError('Please fill in all fields')
      return
    }

    try {
      let response
      if (isRegister) {
        response = await api.post('/auth/register', {
          username,
          email,
          password,
        })
      } else {
        response = await api.post('/auth/login', { email, password })
      }

      const { access_token, user } = response
      localStorage.setItem('authToken', access_token)
      localStorage.setItem('refreshToken', response.refresh_token)
      onLogin(user)
    } catch (err) {
      setError(err.response?.data?.detail || 'Authentication failed')
    }
  }

  const handleGoogleSuccess = async (credentialResponse) => {
    try {
      const res = await api.post('/auth/google', {
        id_token: credentialResponse.credential,
      })
      const { access_token, user } = res
      localStorage.setItem('authToken', access_token)
      localStorage.setItem('refreshToken', res.refresh_token)
      onLogin(user)
    } catch (err) {
      setError('Google sign-in failed. Please try again.')
    }
  }

  return (
    <div className="login-container">
      <div className="login-card">
        <div className="login-header">
          <span className="login-icon">🧠❤️</span>
          <h1>Mental Health Tracker</h1>
        </div>
        <form onSubmit={handleSubmit} className="login-form">
          {error && <div className="error-message">{error}</div>}
          {isRegister && (
            <div className="form-group">
              <label>Username</label>
              <input
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="Choose a username"
              />
            </div>
          )}
          <div className="form-group">
            <label>Email</label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="Enter your email"
            />
          </div>
          <div className="form-group">
            <label>Password</label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Enter your password"
            />
          </div>
          <button type="submit" className="login-btn">
            {isRegister ? 'Create Account' : 'Sign In'}
          </button>
        </form>

        <div className="divider">
          <span>or</span>
        </div>

        {GOOGLE_CLIENT_ID ? (
          <div className="google-login-wrapper">
            <GoogleLogin
              onSuccess={handleGoogleSuccess}
              onError={() => setError('Google sign-in failed')}
              theme="outline"
              size="large"
              text="signin_with"
              shape="rectangular"
            />
          </div>
        ) : (
          <p className="login-note">
            Google sign-in not configured. Set REACT_APP_GOOGLE_CLIENT_ID to enable.
          </p>
        )}

        <p className="toggle-auth" onClick={() => { setIsRegister(!isRegister); setError('') }}>
          {isRegister ? 'Already have an account? Sign In' : "Don't have an account? Register"}
        </p>

        <p className="login-note demo-note">
          Demo: demo@example.com / demo123
        </p>
      </div>
    </div>
  )
}

export default Login
