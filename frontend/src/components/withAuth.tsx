import React, { useEffect } from 'react'
import { useRouter } from 'next/router'
import { useAuth } from '../context/AuthContext'

export default function withAuth<P>(Component: React.ComponentType<P>) {
  return function Authenticated(props: P) {
    const { user, token, loading } = useAuth() as any
    const router = useRouter()

    useEffect(() => {
      // If no token and no user, redirect to login
      if (!loading && !token && !user) {
        router.replace('/login')
      }
    }, [loading, token, user, router])

    // While auth is initializing, avoid flashing protected UI
    if (loading || (token && user === undefined)) {
      return null
    }

    if (!token && !user) return null

    return <Component {...(props as any)} />
  }
}
