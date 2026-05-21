import React, { useState } from 'react'
import { Link } from 'react-router-dom'
import './Sidebar.css'

function Sidebar() {
  const [isOpen, setIsOpen] = useState(true)

  const menuItems = [
    { icon: '📋', label: 'Daily Check-In', path: '/' },
    { icon: '📔', label: 'Journal & Reflection', path: '/journal' },
    { icon: '🎯', label: 'Goals & Motivation', path: '/goals' },
    { icon: '🌟', label: 'Daily Affirmations', path: '/affirmations' },
    { icon: '📊', label: 'Data Visualization', path: '/visualization' },
    { icon: '✅', label: 'Wellness Summary', path: '/summary' },
    { icon: '⚙️', label: 'Settings', path: '/settings' },
  ]

  return (
    <aside className={`sidebar ${isOpen ? 'open' : 'closed'}`}>
      <div className="sidebar-header">
        <button 
          className="sidebar-toggle"
          onClick={() => setIsOpen(!isOpen)}
        >
          ☰
        </button>
      </div>
      <nav className="sidebar-nav">
        {menuItems.map((item, index) => (
          <Link 
            key={index} 
            to={item.path} 
            className="nav-item"
            title={item.label}
          >
            <span className="nav-icon">{item.icon}</span>
            {isOpen && <span className="nav-label">{item.label}</span>}
          </Link>
        ))}
      </nav>
    </aside>
  )
}

export default Sidebar