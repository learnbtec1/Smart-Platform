import type { AppProps } from 'next/app'
import { AuthProvider, useAuth } from '../src/context/AuthContext'
import Header from '../src/components/Header'
import '../styles/globals.css'
import { useRouter } from 'next/router'
import React, { useEffect } from 'react'

function ProtectedRoute({ children, requireAuth }: { children: React.ReactNode; requireAuth: boolean }) {
  const { user, loading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!loading && requireAuth && !user) {
      router.push('/login');
    }
  }, [loading, user, requireAuth, router]);

  if (requireAuth) {
    if (loading) return <div>Loading...</div>;
    if (!user) return null; // redirecting
  }

  return <>{children}</>;
}

export default function App({ Component, pageProps }: AppProps) {
  const requireAuth = (Component as any).authRequired || false;

  return (
    <AuthProvider>
      <Header />
      <ProtectedRoute requireAuth={requireAuth}>
        <Component {...pageProps} />
      </ProtectedRoute>
    </AuthProvider>
  )
}
