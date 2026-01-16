import React, { useState, useEffect } from 'react'
import { api } from '../src/lib/api'
import { useAuth } from '../src/context/AuthContext'
import Router from 'next/router'

export default function VirtualTutorPage() {
  const { isAuthenticated } = useAuth()
  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState<Array<{ from: string; text: string }>>([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (!isAuthenticated) Router.replace('/login')
  }, [isAuthenticated])

  async function sendQuestion(e?: React.FormEvent) {
    e?.preventDefault()
    if (!question.trim()) return
    const q = question.trim()
    setMessages((m) => [...m, { from: 'user', text: q }])
    setQuestion('')
    setLoading(true)
    try {
      // POST to the backend virtual tutor endpoint
      // using api helper which injects auth token
      const payload = { question: q }
      const res = await api.post('/virtual-tutor/query', payload)
      // backend may return { answer: '...' } or similar
      const text = (res && (res.answer || res.text || res.message)) || JSON.stringify(res)
      setMessages((m) => [...m, { from: 'assistant', text }])
    } catch (err: any) {
      setMessages((m) => [...m, { from: 'assistant', text: err.message || 'Error' }])
    } finally {
      setLoading(false)
    }
  }

  if (!isAuthenticated) return null

  return (
    <main style={{ maxWidth: 800, margin: '24px auto', padding: '0 16px' }}>
      <h1>Virtual Tutor</h1>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
        <div style={{ minHeight: 300, border: '1px solid #e5e7eb', padding: 12, borderRadius: 8, overflow: 'auto' }}>
          {messages.map((m, i) => (
            <div key={i} style={{ marginBottom: 8 }}>
              <strong style={{ textTransform: 'capitalize' }}>{m.from}:</strong>
              <div>{m.text}</div>
            </div>
          ))}
        </div>

        <form onSubmit={sendQuestion} style={{ display: 'flex', gap: 8 }}>
          <input value={question} onChange={(e) => setQuestion(e.target.value)} placeholder="Ask the tutor..." style={{ flex: 1, padding: 8 }} />
          <button type="submit" disabled={loading} style={{ padding: '8px 12px' }}>{loading ? 'Thinking...' : 'Ask'}</button>
        </form>
      </div>
    </main>
  )
}
