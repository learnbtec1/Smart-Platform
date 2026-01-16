const BASE = process.env.NEXT_PUBLIC_API_BASE_URL || "http://127.0.0.1:8000/api/v1";

// in-memory token (preferred) — can be set by AuthContext
let inMemoryToken: string | null = null;

export function setAccessToken(token: string | null) {
  inMemoryToken = token;
  try {
    if (typeof window !== 'undefined') {
      if (token) localStorage.setItem('access_token', token);
      else localStorage.removeItem('access_token');
    }
  } catch (e) {
    // ignore
  }
}

export function getAccessToken() {
  if (inMemoryToken) return inMemoryToken;
  if (typeof window !== 'undefined') return localStorage.getItem('access_token');
  return null;
}

async function request(path: string, opts: RequestInit = {}) {
  const token = getAccessToken();
  const headers: any = Object.assign({ "Content-Type": "application/json" }, opts.headers || {});
  if (token) headers.Authorization = `Bearer ${token}`;
  const res = await fetch(`${BASE}${path}`, { ...opts, headers });
  if (!res.ok) {
    const text = await res.text();
    throw new Error(text || res.statusText);
  }
  return res.json().catch(() => null);
}

export const api = {
  get: (p: string) => request(p, { method: "GET" }),
  post: (p: string, body?: any) => request(p, { method: "POST", body: JSON.stringify(body) }),
  put: (p: string, body?: any) => request(p, { method: "PUT", body: JSON.stringify(body) }),
  del: (p: string) => request(p, { method: "DELETE" }),
  BASE,
  setAccessToken,
  getAccessToken,
};
