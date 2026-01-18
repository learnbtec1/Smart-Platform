import React, { createContext, useContext, useState, useEffect } from 'react';
import api from '../lib/api';
import { useRouter } from 'next/router';

const AuthContext = createContext<any>(null);

export const AuthProvider = ({ children }: { children: React.ReactNode }) => {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const loadUser = async () => {
            try {
                // strict: read directly from localStorage first and bail out if missing/empty
                let stored: string | null = null;
                try {
                    stored = typeof window !== 'undefined' ? localStorage.getItem('access_token') : null;
                } catch (e) {
                    stored = null;
                }

                if (!stored) {
                    // no token available — avoid calling /users/me to prevent 401 noise
                    setUser(null);
                    setLoading(false);
                    return;
                }

                // token exists: initialize in-memory and fetch current user
                api.setAccessToken(stored);
                const res = await api.get('/users/me');
                setUser(res);
            } catch (err) {
                console.log("لم يتم تسجيل الدخول بعد - وهذا طبيعي");
                setUser(null);
            } finally {
                setLoading(false);
            }
        };
        loadUser();
    }, []);

    const login = async (a: any, b?: any) => {
        setLoading(true);
        try {
            // Normalize credentials to username/password to match OAuth2 password flow
            let username: string;
            let password: string;
            if (typeof a === 'string') {
                username = a;
                password = b || '';
            } else {
                username = a.username || a.email || '';
                password = a.password || '';
            }

            const params = new URLSearchParams();
            params.append('username', String(username));
            params.append('password', String(password));

            const res = await fetch(`${api.BASE}/login/access-token`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
                body: params.toString(),
            });

            if (!res.ok) {
                let detail: any = null;
                try {
                    detail = await res.json();
                } catch (e) {
                    detail = await res.text().catch(() => null);
                }
                const msg = typeof detail === 'string' ? detail : (detail?.detail || detail?.message || JSON.stringify(detail) || res.statusText);
                throw new Error(msg || res.statusText);
            }

            const data = await res.json().catch(() => null);
            const token = data?.access_token || data?.data?.access_token || null;
            if (token) {
                try {
                    localStorage.setItem('access_token', token);
                    // ensure api module knows the token in-memory and that the
                    // global fetch wrapper is installed before we call /users/me.
                    await new Promise<void>((resolve) => {
                        try {
                            api.setAccessToken(token);
                        } catch (e) {}
                        resolve();
                    });
                    try {
                        // eslint-disable-next-line no-console
                        console.log('[Auth] token saved to localStorage and api in-memory set:', api.getAccessToken());
                    } catch (e) {}
                } catch (e) {}
            }

            // Ask the api client for the current user; the client will attach the
            // Authorization header from the in-memory/local token. Avoid passing
            // a manual header here to keep token handling centralized in `api`.
            try {
                // eslint-disable-next-line no-console
                console.log('[Auth] received token:', token);
            } catch (e) {}
            const userRes = await api.get('/users/me');
            setUser(userRes);
            setLoading(false);
            return userRes;
        } catch (err: any) {
            setLoading(false);
            throw new Error(err?.message || 'فشل تسجيل الدخول');
        }
    };

    const router = useRouter();

    const logout = async () => {
        try {
            api.setAccessToken(null);
            try { if (typeof window !== 'undefined') localStorage.removeItem('access_token'); } catch (e) {}
        } catch (e) {}
        setUser(null);
        try {
            if (typeof window !== 'undefined') router.push('/login');
        } catch (e) {}
    };

    const isAuthenticated = !!user;

    return (
        <AuthContext.Provider value={{ user, loading, login, logout, isAuthenticated }}>
            {!loading && children}
        </AuthContext.Provider>
    );
};

export const useAuth = () => useContext(AuthContext);
