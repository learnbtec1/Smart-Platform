import Link from 'next/link'
import React from 'react'
import { useAuth } from '../context/AuthContext'
import LogoutButton from './LogoutButton'

export default function Header() {
  const { isAuthenticated, token, user } = useAuth()
  const displayName = user?.full_name || user?.email || null
  return (
    <header style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '12px 20px', borderBottom: '1px solid #eee' }}>
      <div style={{ display: 'flex', gap: 12, alignItems: 'center' }}>
        <Link href="/"> <a style={{ fontWeight: 700 }}>BTEC</a> </Link>
        <nav style={{ display: 'flex', gap: 8 }}>
          <Link href="/"> <a>Home</a> </Link>
          <Link href="/about"> <a>About</a> </Link>
        </nav>
      </div>
      <div style={{ display: 'flex', gap: 12, alignItems: 'center' }}>
        {isAuthenticated ? (
          <>
            <span style={{ fontSize: 12, color: '#555' }}>{displayName ? `Signed in as ${displayName}` : 'Signed in'}</span>
            <LogoutButton />
          </>
        ) : (
          <>
            <Link href="/login"><a>Login</a></Link>
            <Link href="/signup"><a>Sign up</a></Link>
          </>
        )}
      </div>
    </header>
  )
}
