import Link from 'next/link'
import React, { useEffect } from 'react'
import { useAuth } from '../src/context/AuthContext'
import Router from 'next/router'

export default function Dashboard() {
  const { isAuthenticated } = useAuth()

  useEffect(() => {
    if (!isAuthenticated) {
      Router.replace('/login')
    }
  }, [isAuthenticated])

  const cardStyle: React.CSSProperties = {
    border: '1px solid #e5e7eb',
    padding: 16,
    borderRadius: 8,
    minWidth: 200,
    textAlign: 'center',
  }

  if (!isAuthenticated) return null

  return (
    <main style={{ maxWidth: 960, margin: '32px auto', padding: '0 16px' }}>
      <h1 style={{ marginBottom: 8 }}>Main Dashboard</h1>
      <p style={{ color: '#666', marginBottom: 24 }}>Access core features from the cards below.</p>

      <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap' }}>
        <Link href="/virtual-tutor">
          <a style={cardStyle}>
            <h3>Virtual Tutor</h3>
            <p>Interactive AI tutor and learning assistant.</p>
          </a>
        </Link>

        <Link href="/learning-materials">
          <a style={cardStyle}>
            <h3>Learning Materials</h3>
            <p>Browse and manage course materials.</p>
          </a>
        </Link>

        <Link href="/assessments">
          <a style={cardStyle}>
            <h3>Assessments</h3>
            <p>Create and review assessments.</p>
          </a>
        </Link>
      </div>
    </main>
  )
}
