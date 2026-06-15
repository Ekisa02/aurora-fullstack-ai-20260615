import React, { useState } from 'react'

const API_BASE = 'http://localhost:8000/api'

export default function App() {
  const [message, setMessage] = useState('')
  const [reply, setReply] = useState('')
  const [useContext, setUseContext] = useState(true)
  const [contexts, setContexts] = useState([])
  const [ingestText, setIngestText] = useState('FastAPI is great for building APIs with Python.')
  const [searchQuery, setSearchQuery] = useState('What is FastAPI?')
  const [searchResults, setSearchResults] = useState([])
  const [loading, setLoading] = useState(false)

  const sendChat = async () => {
    setLoading(true)
    try {
      const res = await fetch(`${API_BASE}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message, use_context: useContext, top_k: 3 })
      })
      const data = await res.json()
      setReply(data.reply || '')
      setContexts(data.contexts || [])
    } catch (e) {
      setReply(`Error: ${e.message}`)
    } finally {
      setLoading(false)
    }
  }

  const ingest = async () => {
    setLoading(true)
    try {
      const texts = ingestText.split('\n').map(t => t.trim()).filter(Boolean)
      const res = await fetch(`${API_BASE}/ingest`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ texts })
      })
      await res.json()
    } catch (e) {
      console.error(e)
    } finally {
      setLoading(false)
    }
  }

  const search = async () => {
    setLoading(true)
    try {
      const res = await fetch(`${API_BASE}/search?query=${encodeURIComponent(searchQuery)}&k=3`)
      const data = await res.json()
      setSearchResults(data.results || [])
    } catch (e) {
      console.error(e)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ fontFamily: 'system-ui, sans-serif', margin: '2rem', maxWidth: 820 }}>
      <h1>Aurora Fullstack AI</h1>
      <section style={{ marginBottom: '2rem' }}>
        <h2>Chat</h2>
        <textarea rows={3} style={{ width: '100%' }} placeholder="Ask a question..." value={message} onChange={e => setMessage(e.target.value)} />
        <label style={{ display: 'block', margin: '0.5rem 0' }}>
          <input type="checkbox" checked={useContext} onChange={e => setUseContext(e.target.checked)} /> Use context (RAG)
        </label>
        <button onClick={sendChat} disabled={loading || !message}>Send</button>
        <div style={{ marginTop: '1rem', whiteSpace: 'pre-wrap' }}>
          <strong>Reply:</strong>
          <div>{reply}</div>
        </div>
        {contexts?.length > 0 && (
          <div style={{ marginTop: '1rem' }}>
            <strong>Contexts:</strong>
            <ol>
              {contexts.map(c => (
                <li key={c.doc_id}>[{c.doc_id}] {c.content} (score: {c.score.toFixed(3)})</li>
              ))}
            </ol>
          </div>
        )}
      </section>
      <section style={{ marginBottom: '2rem' }}>
        <h2>Ingest Documents</h2>
        <p>Enter one or more lines; each line is a separate document.</p>
        <textarea rows={4} style={{ width: '100%' }} value={ingestText} onChange={e => setIngestText(e.target.value)} />
        <button onClick={ingest} disabled={loading}>Ingest</button>
      </section>
      <section>
        <h2>Search</h2>
        <input style={{ width: '100%' }} value={searchQuery} onChange={e => setSearchQuery(e.target.value)} placeholder="Search query" />
        <button onClick={search} disabled={loading || !searchQuery}>Search</button>
        <ul>
          {searchResults.map(r => (
            <li key={r.doc_id}>[{r.doc_id}] {r.content} (score: {r.score.toFixed(3)})</li>
          ))}
        </ul>
      </section>
    </div>
  )
}
