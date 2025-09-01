import { useState, useEffect, useRef } from 'react'
import ReactMarkdown from 'react-markdown'
import './App.css'

function App() {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const messagesEndRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const sendMessage = async () => {
    if (!input.trim()) return

    const userMessage = input.trim()
    setInput('')
    setMessages(prev => [...prev, { type: 'user', content: userMessage }])
    setLoading(true)

    try {
      const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000'
      const response = await fetch(`${apiUrl}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: userMessage })
      })

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }

      const data = await response.json()

      // Add bot response
      setMessages(prev => [...prev, { type: 'bot', content: data.response }])

    } catch (error) {
      console.error('Error sending message:', error)
      setMessages(prev => [...prev, {
        type: 'bot',
        content: 'Sorry, something went wrong. Please try again.'
      }])
    } finally {
      setLoading(false)
    }
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      sendMessage()
    }
  }

  return (
    <div className="chat-container">
      <header className="chat-header">
        <h1>
          <span style={{ fontSize: '1.5rem', marginRight: '0.5rem' }}>📊</span>
          FinAI Assistant
        </h1>
        <div className="subtitle">Your Intelligent Financial Companion • Powered by AI</div>
      </header>

      <div className="messages-container">
        {messages.length === 0 && (
          <div className="welcome-message">
            <p>
              <strong>Welcome to FinAI!</strong><br />
              I'm your intelligent financial assistant powered by AI and real-time market data.
            </p>
            <div style={{ 
              marginTop: '1.5rem', 
              fontSize: '0.9rem', 
              opacity: 0.9,
              display: 'grid',
              gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
              gap: '0.75rem',
              textAlign: 'left'
            }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <span style={{ color: 'var(--accent-color)' }}>📈</span>
                Stock prices & analysis
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <span style={{ color: 'var(--accent-color)' }}>💰</span>
                Investment advice
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <span style={{ color: 'var(--accent-color)' }}>📰</span>
                Market trends & news
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <span style={{ color: 'var(--accent-color)' }}>📊</span>
                Portfolio insights
              </div>
            </div>
          </div>
        )}

        {messages.map((message, index) => (
          <div key={index} className={`message ${message.type}`}>
            <div className="message-content">
              {message.type === 'bot' ? (
                <ReactMarkdown 
                  components={{
                    h1: ({children}) => <h1 style={{ fontSize: '1.25rem', fontWeight: '600', margin: '0.5rem 0', color: 'var(--accent-color)' }}>{children}</h1>,
                    h2: ({children}) => <h2 style={{ fontSize: '1.1rem', fontWeight: '600', margin: '0.5rem 0', color: 'var(--accent-color)' }}>{children}</h2>,
                    h3: ({children}) => <h3 style={{ fontSize: '1rem', fontWeight: '600', margin: '0.5rem 0', color: 'var(--accent-color)' }}>{children}</h3>,
                    p: ({children}) => <p style={{ margin: '0.5rem 0', lineHeight: '1.6' }}>{children}</p>,
                    ul: ({children}) => <ul style={{ margin: '0.5rem 0', paddingLeft: '1.5rem' }}>{children}</ul>,
                    ol: ({children}) => <ol style={{ margin: '0.5rem 0', paddingLeft: '1.5rem' }}>{children}</ol>,
                    li: ({children}) => <li style={{ margin: '0.25rem 0', lineHeight: '1.5' }}>{children}</li>,
                    strong: ({children}) => <strong style={{ color: 'var(--accent-color)', fontWeight: '600' }}>{children}</strong>,
                    em: ({children}) => <em style={{ color: 'var(--text-secondary)', fontStyle: 'italic' }}>{children}</em>,
                    code: ({children}) => (
                      <code style={{ 
                        backgroundColor: 'rgba(0, 212, 170, 0.1)', 
                        color: 'var(--accent-color)', 
                        padding: '0.125rem 0.25rem', 
                        borderRadius: '0.25rem',
                        fontSize: '0.875rem',
                        fontFamily: 'JetBrains Mono, monospace'
                      }}>
                        {children}
                      </code>
                    ),
                    blockquote: ({children}) => (
                      <blockquote style={{ 
                        borderLeft: '3px solid var(--accent-color)', 
                        paddingLeft: '1rem', 
                        margin: '0.5rem 0',
                        backgroundColor: 'rgba(0, 212, 170, 0.05)',
                        borderRadius: '0 0.25rem 0.25rem 0'
                      }}>
                        {children}
                      </blockquote>
                    )
                  }}
                >
                  {message.content}
                </ReactMarkdown>
              ) : (
                message.content.split('\n').map((line, lineIndex) => (
                  <div key={lineIndex} style={{ marginBottom: lineIndex < message.content.split('\n').length - 1 ? '0.5rem' : 0 }}>
                    {line}
                  </div>
                ))
              )}
            </div>
          </div>
        ))}

        {loading && (
          <div className="message bot">
            <div className="message-content loading">
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
                <div className="typing-indicator">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
                <span style={{ fontSize: '0.875rem', opacity: 0.7 }}>Analyzing market data...</span>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <div className="input-container">
        <textarea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Ask me about stocks, investments, market analysis..."
          disabled={loading}
          rows={1}
        />
        <button
          onClick={sendMessage}
          disabled={loading || !input.trim()}
        >
          {loading ? 'Analyzing...' : 'Send'}
        </button>
      </div>
    </div>
  )
}

export default App
