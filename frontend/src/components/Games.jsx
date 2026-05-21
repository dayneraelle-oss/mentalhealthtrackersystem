import React, { useState, useEffect } from 'react'
import { playSound } from '../services/notifications'
import './Games.css'

function Games() {
  const [activeGame, setActiveGame] = useState(null)

  const games = [
    { id: 'puzzle', name: 'Puzzle Master', icon: '🧩', description: 'Solve calming puzzles' },
    { id: 'color', name: 'Color Zen', icon: '🎨', description: 'Relax with colors' },
    { id: 'wordflow', name: 'Word Flow', icon: '📝', description: 'Flow with words' },
    { id: 'meditation', name: 'Meditation Guide', icon: '🧘', description: 'Guided breathing' },
    { id: 'blocks', name: 'Block Builder', icon: '🧱', description: 'Stack and match' },
    { id: 'memory', name: 'Memory Match', icon: '🎴', description: 'Match pairs to relax' }
  ]

  return (
    <div className="games-container">
      {!activeGame ? (
        <div className="games-menu">
          <h2>🧘 Relaxing Games</h2>
          <p>Choose a game to help you unwind</p>
          <div className="games-grid">
            {games.map(game => (
              <button 
                key={game.id} 
                className="game-card"
                onClick={() => setActiveGame(game.id)}
              >
                <span className="game-icon">{game.icon}</span>
                <span className="game-name">{game.name}</span>
                <span className="game-desc">{game.description}</span>
              </button>
            ))}
          </div>
        </div>
      ) : (
        <div className="game-play">
          <button className="back-btn" onClick={() => setActiveGame(null)}>← Back to Games</button>
          {activeGame === 'puzzle' && <PuzzleMaster />}
          {activeGame === 'color' && <ColorZen />}
          {activeGame === 'wordflow' && <WordFlow />}
          {activeGame === 'meditation' && <MeditationGuide />}
          {activeGame === 'blocks' && <BlockBuilder />}
          {activeGame === 'memory' && <MemoryMatch />}
        </div>
      )}
    </div>
  )
}

function PuzzleMaster() {
  const [tiles, setTiles] = useState([1, 2, 3, 4, 5, 6, 7, 8, 0])
  const [moves, setMoves] = useState(0)

  useEffect(() => {
    shuffleTiles()
  }, [])

  const shuffleTiles = () => {
    let arr = [1, 2, 3, 4, 5, 6, 7, 8, 0]
    for (let i = arr.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [arr[i], arr[j]] = [arr[j], arr[i]]
    }
    setTiles(arr)
    setMoves(0)
  }

  const moveTile = (index) => {
    const emptyIndex = tiles.indexOf(0)
    const validMoves = [emptyIndex - 1, emptyIndex + 1, emptyIndex - 3, emptyIndex + 3]
    if (!validMoves.includes(index)) return
    
    const newTiles = [...tiles]
    ;[newTiles[index], newTiles[emptyIndex]] = [newTiles[emptyIndex], newTiles[index]]
    setTiles(newTiles)
    setMoves(m => m + 1)
  }

  const isSolved = () => {
    return tiles.join('') === '123456780'
  }

  return (
    <div className="puzzle-game">
      <h3>🧩 Puzzle Master</h3>
      <p className="game-info">Slide the tiles to order 1-8</p>
      <div className="puzzle-board">
        {tiles.map((num, i) => (
          <button 
            key={i} 
            className={`puzzle-tile ${num === 0 ? 'empty' : ''}`}
            onClick={() => moveTile(i)}
            disabled={num === 0}
          >
            {num || ''}
          </button>
        ))}
      </div>
      <p className="moves-count">Moves: {moves}</p>
      {isSolved() && <div className="win-msg">🎉 Congratulations! Solved!</div>}
      <button className="shuffle-btn" onClick={shuffleTiles}>New Game</button>
    </div>
  )
}

function ColorZen() {
  const colors = ['#FFE66D', '#4ECDC4', '#FF6B6B', '#A8E6CF', '#DDA0DD', '#87CEEB', '#FFB347', '#98D8C8']
  const [palette, setPalette] = useState(colors.slice(0, 4))
  const [selectedColor, setSelectedColor] = useState(colors[0])
  const [grid, setGrid] = useState(() => Array(64).fill('#fff'))

  const paintCell = (index) => {
    const newGrid = [...grid]
    newGrid[index] = selectedColor
    setGrid(newGrid)
  }

  const changePalette = () => {
    const start = Math.floor(Math.random() * (colors.length - 4))
    setPalette(colors.slice(start, start + 4))
  }

  return (
    <div className="color-game">
      <h3>🎨 Color Zen</h3>
      <p className="game-info">Click a color, then click cells to paint</p>
      <div className="color-palette">
        {palette.map((color, i) => (
          <button 
            key={i}
            className={`color-swatch ${selectedColor === color ? 'selected' : ''}`}
            style={{ backgroundColor: color }}
            onClick={() => setSelectedColor(color)}
          />
        ))}
        <button className="change-palette-btn" onClick={changePalette}>🎲</button>
      </div>
      <div className="color-grid">
        {grid.map((color, i) => (
          <div 
            key={i} 
            className="color-cell"
            style={{ backgroundColor: color }}
            onClick={() => paintCell(i)}
          />
        ))}
      </div>
      <button className="clear-btn" onClick={() => setGrid(Array(64).fill('#fff'))}>Clear</button>
    </div>
  )
}

function WordFlow() {
  const prompts = [
    'What am I grateful for today?',
    'How am I feeling right now?',
    'What made me smile recently?',
    'What is one thing I achieved?',
    'What challenge did I overcome?',
    'What does peace feel like?',
    'What brings me joy?',
    'How can I be kind to myself?',
    'What am I looking forward to?',
    'What lesson did I learn today?'
  ]

  const [currentPrompt, setCurrentPrompt] = useState(() => Math.floor(Math.random() * prompts.length))
  const [userWords, setUserWords] = useState('')
  const [savedEntries, setSavedEntries] = useState(() => {
    const saved = localStorage.getItem('wordFlowEntries')
    return saved ? JSON.parse(saved) : []
  })
  const [view, setView] = useState('writing')

  useEffect(() => {
    localStorage.setItem('wordFlowEntries', JSON.stringify(savedEntries))
  }, [savedEntries])

  const handleSubmit = (e) => {
    e.preventDefault()
    if (!userWords.trim()) return
    
    const newEntry = {
      prompt: prompts[currentPrompt],
      text: userWords,
      date: new Date().toISOString()
    }
    
    const updated = [newEntry, ...savedEntries]
    setSavedEntries(updated)
    localStorage.setItem('wordFlowEntries', JSON.stringify(updated))
    playSound('success')
    setUserWords('')
    setCurrentPrompt(Math.floor(Math.random() * prompts.length))
  }

  const nextPrompt = () => {
    setCurrentPrompt(Math.floor(Math.random() * prompts.length))
    setUserWords('')
  }

  return (
    <div className="wordflow-game">
      <h3>📝 Word Flow</h3>
      <p className="game-info">Let your thoughts flow freely</p>
      
      <div className="wordflow-tabs">
        <button 
          className={`tab-btn ${view === 'writing' ? 'active' : ''}`}
          onClick={() => setView('writing')}
        >
          Write
        </button>
        <button 
          className={`tab-btn ${view === 'entries' ? 'active' : ''}`}
          onClick={() => setView('entries')}
        >
          My Entries ({savedEntries.length})
        </button>
      </div>

      {view === 'writing' ? (
        <div className="writing-area">
          <div className="prompt-box">
            <p className="prompt">{prompts[currentPrompt]}</p>
            <button className="skip-btn" onClick={nextPrompt}>Skip →</button>
          </div>
          
          <form onSubmit={handleSubmit}>
            <textarea
              value={userWords}
              onChange={(e) => setUserWords(e.target.value)}
              placeholder="Let your thoughts flow..."
              rows={5}
            />
            <button type="submit" className="save-btn">Save Entry</button>
          </form>
        </div>
      ) : (
        <div className="entries-area">
          {savedEntries.length === 0 ? (
            <p className="empty">No entries yet. Start writing!</p>
          ) : (
            savedEntries.slice(0, 10).map((entry, idx) => (
              <div key={idx} className="entry-card">
                <p className="entry-prompt">{entry.prompt}</p>
                <p className="entry-text">{entry.text}</p>
                <p className="entry-date">{new Date(entry.date).toLocaleDateString()}</p>
              </div>
            ))
          )}
        </div>
      )}
    </div>
)
}

function MeditationGuide() {
  const [phase, setPhase] = useState('inhale')
  const [count, setCount] = useState(4)
  const [isActive, setIsActive] = useState(false)

  useEffect(() => {
    let interval
    if (isActive) {
      interval = setInterval(() => {
        setCount(c => {
          if (c <= 1) {
            setPhase(p => {
              if (p === 'inhale') return 'hold'
              if (p === 'hold') return 'exhale'
              return 'inhale'
            })
            return phase === 'inhale' ? 4 : phase === 'hold' ? 7 : 8
          }
          return c - 1
        })
      }, 1000)
    }
    return () => clearInterval(interval)
  }, [isActive, phase])

  const phases = {
    inhale: { text: 'Breathe In', instruction: 'Slowly fill your lungs', color: '#4ECDC4' },
    hold: { text: 'Hold', instruction: 'Pause and relax', color: '#FFE66D' },
    exhale: { text: 'Breathe Out', instruction: 'Release slowly', color: '#FF6B6B' }
  }

  const currentPhase = phases[phase]

  return (
    <div className="meditation-game">
      <h3>🧘 Meditation Guide</h3>
      <p className="game-info">Follow the breathing circle</p>
      <div className="breath-circle" style={{ backgroundColor: currentPhase.color }}>
        <span className="phase-text">{currentPhase.text}</span>
      </div>
      <p className="instruction">{currentPhase.instruction}</p>
      <p className="count">{isActive ? count : '--'}</p>
      <div className="meditation-controls">
        <button onClick={() => { setIsActive(!isActive); setCount(4); setPhase('inhale') }}>
          {isActive ? '⏹ Stop' : '▶ Start'}
        </button>
      </div>
    </div>
  )
}

function BlockBuilder() {
  const [grid, setGrid] = useState(() => Array(8).fill(null).map(() => Array(8).fill(null)))
  const [score, setScore] = useState(0)
  const [currentBlock, setCurrentBlock] = useState(null)
  const [gameOver, setGameOver] = useState(false)
  const colors = ['#FF6B6B', '#4ECDC4', '#FFE66D', '#A8E6CF', '#DDA0DD', '#87CEEB']

  useEffect(() => {
    spawnBlock()
  }, [])

  const spawnBlock = () => {
    const type = Math.floor(Math.random() * 3)
    const color = colors[Math.floor(Math.random() * colors.length)]
    let block
    if (type === 0) {
      block = [[color]]
    } else if (type === 1) {
      block = [[color, color]]
    } else {
      block = [[color], [color]]
    }
    setCurrentBlock({ block, color, row: 0, col: 3 })
  }

  const placeBlock = (row, col) => {
    if (!currentBlock || gameOver) return
    const newGrid = grid.map(r => [...r])
    let canPlace = true
    currentBlock.block.forEach((r, i) => {
      r.forEach((c, j) => {
        if (row + i >= 8 || col + j >= 8 || newGrid[row + i][col + j]) canPlace = false
      })
    })
    if (!canPlace) return
    currentBlock.block.forEach((r, i) => {
      r.forEach((c, j) => {
        newGrid[row + i][col + j] = c
      })
    })
    setGrid(newGrid)
    checkLines(newGrid)
    spawnBlock()
  }

  const checkLines = (newGrid) => {
    let lines = 0
    newGrid.forEach(row => {
      if (row.every(c => c)) lines++
    })
    setScore(s => s + lines * 100)
    checkGameOver(newGrid)
  }

  const checkGameOver = (newGrid) => {
    if (newGrid[0].some(c => c)) setGameOver(true)
  }

  const rotate = () => {
    if (!currentBlock) return
    const rotated = currentBlock.block[0].map((_, i) => 
      currentBlock.block.map(row => row[i]).reverse()
    )
    setCurrentBlock({ ...currentBlock, block: rotated })
  }

  return (
    <div className="blocks-game">
      <h3>🧱 Block Builder</h3>
      <p className="game-info">Place blocks to clear lines</p>
      <p className="score-display">Score: {score}</p>
      {gameOver && <div className="game-over">Game Over! Final Score: {score}</div>}
      <div className="blocks-grid">
        {grid.map((row, i) => (
          <div key={i} className="blocks-row">
            {row.map((cell, j) => (
              <div 
                key={j} 
                className="blocks-cell"
                style={{ backgroundColor: cell || '#f0f0f0' }}
                onClick={() => placeBlock(i, j)}
              />
            ))}
          </div>
        ))}
      </div>
      {currentBlock && (
        <div className="current-preview">
          <p>Current Block:</p>
          <div className="preview-grid">
            {currentBlock.block.map((row, i) => (
              <div key={i} className="preview-row">
                {row.map((c, j) => (
                  <div key={j} className="preview-cell" style={{ backgroundColor: c }} />
                ))}
              </div>
            ))}
          </div>
          <div className="preview-controls">
            <button onClick={rotate}>🔄 Rotate</button>
            <button onClick={spawnBlock}>🎲 New</button>
          </div>
        </div>
      )}
      <button className="reset-btn" onClick={() => { setGrid(Array(8).fill(null).map(() => Array(8).fill(null))); setScore(0); setGameOver(false); spawnBlock() }}>
        🔄 Reset
      </button>
    </div>
  )
}

function MemoryMatch() {
  const emojis = ['🌸', '🌺', '🌻', '🌹', '🌷', '🍀', '🌵', '🍃', '🦋', '🐝', '🐦', '🌈']
  const [cards, setCards] = useState([])
  const [flipped, setFlipped] = useState([])
  const [matched, setMatched] = useState([])
  const [moves, setMoves] = useState(0)
  const [gameWon, setGameWon] = useState(false)

  const initGame = () => {
    const selectedEmojis = emojis.slice(0, 8)
    const cardPairs = [...selectedEmojis, ...selectedEmojis]
    const shuffled = cardPairs
      .map((emoji, i) => ({ emoji, id: i }))
      .sort(() => Math.random() - 0.5)
    setCards(shuffled)
    setFlipped([])
    setMatched([])
    setMoves(0)
    setGameWon(false)
  }

  useEffect(() => {
    initGame()
  }, [])

  const handleCardClick = (index) => {
    if (flipped.length === 2 || matched.includes(index) || flipped.includes(index)) return
    
    playSound('click')
    const newFlipped = [...flipped, index]
    setFlipped(newFlipped)

    if (newFlipped.length === 2) {
      setMoves(m => m + 1)
      const [first, second] = newFlipped
      if (cards[first].emoji === cards[second].emoji) {
        setMatched([...matched, first, second])
        setFlipped([])
        playSound('match')
        if (matched.length + 2 === cards.length) {
          setGameWon(true)
          playSound('success')
        }
      } else {
        setTimeout(() => setFlipped([]), 1000)
      }
    }
  }

  const getCardClass = (index) => {
    if (flipped.includes(index) || matched.includes(index)) return 'flipped'
    return ''
  }

  return (
    <div className="memory-game">
      <h3>🎴 Memory Match</h3>
      <p className="game-info">Flip cards to find matching pairs</p>
      <div className="memory-stats">
        <span>Moves: {moves}</span>
        <button onClick={initGame}>🔄 Restart</button>
      </div>
      {gameWon && <div className="win-message">🎉 You won in {moves} moves!</div>}
      <div className="memory-grid">
        {cards.map((card, index) => (
          <button
            key={index}
            className={`memory-card ${getCardClass(index)}`}
            onClick={() => handleCardClick(index)}
            disabled={matched.includes(index)}
          >
            <span className="card-front">?</span>
            <span className="card-back">{card.emoji}</span>
          </button>
        ))}
      </div>
    </div>
  )
}

export default Games