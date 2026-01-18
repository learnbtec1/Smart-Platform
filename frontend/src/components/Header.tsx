import Link from 'next/link'
import React from 'react'
import { useAuth } from '../context/AuthContext'
import LogoutButton from './LogoutButton'

export default function Header() {
  const { user } = useAuth()
  const displayName = user?.full_name || user?.email || 'تم تسجيل الدخول'
  return (
    <header className="flex items-center justify-between p-4 border-b bg-white/70 backdrop-blur-sm sticky top-0 z-40">
      <div className="flex items-center gap-4">
        <Link href="/" className="font-bold text-lg">BTEC</Link>
        <nav className="hidden md:flex gap-4">
          <Link href="/">Home</Link>
          <Link href="/about">About</Link>
        </nav>
      </div>
      <div className="flex items-center gap-4">
        {user ? (
          <>
            <span className="text-sm text-slate-600">{displayName}</span>
            <LogoutButton />
          </>
        ) : (
          <>
            <Link href="/login" className="text-sm">تسجيل الدخول</Link>
            <Link href="/signup" className="text-sm">إنشاء حساب</Link>
          </>
        )}
      </div>
    </header>
  )
}
