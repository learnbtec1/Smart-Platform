import React, { createContext, useContext, useEffect, useState } from 'react';
import { api } from '../lib/api';

type AuthContextValue = {
  token: string | null;
  login: (token: string) => void;
  logout: () => void;
  isAuthenticated: boolean;
  user: any | null;
  refreshUser: () => Promise<void>;
};

const AuthContext = createContext<AuthContextValue | undefined>(undefined);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [token, setToken] = useState<string | null>(null);
  const [user, setUser] = useState<any | null>(null);

  useEffect(() => {
    // initialize from storage if present
    try {
      const t = typeof window !== 'undefined' ? localStorage.getItem('access_token') : null;
      if (t) {
        setToken(t);
        api.setAccessToken(t);
        // fetch current user
        api.get('/users/me').then((u) => setUser(u)).catch(() => setUser(null));
      }
    } catch (e) {
      // ignore
    }
  }, []);

  function login(newToken: string) {
    setToken(newToken);
    api.setAccessToken(newToken);
    // fetch and cache user
    api.get('/users/me').then((u) => setUser(u)).catch(() => setUser(null));
  }

  function logout() {
    setToken(null);
    api.setAccessToken(null);
    setUser(null);
    try {
      if (typeof window !== 'undefined') localStorage.removeItem('access_token');
    } catch (e) {}
    // optional: navigate to login — consumer can handle
  }

  async function refreshUser() {
    try {
      const u = await api.get('/users/me');
      setUser(u);
    } catch (e) {
      setUser(null);
    }
  }

  const value: AuthContextValue = {
    token,
    login,
    logout,
    isAuthenticated: !!token,
    user,
    refreshUser,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used within AuthProvider');
  return ctx;
}
