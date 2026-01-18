const BASE = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://127.0.0.1:8000/api/v1';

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
    // ignore storage errors
  }
  // install or uninstall the fetch wrapper so other code sees the header immediately
  try {
    if (token) installFetchWrapper();
    else uninstallFetchWrapper();
  } catch (e) {}
}

// Also update a global fetch wrapper so other code using fetch gets the
// Authorization header immediately after setAccessToken is called.
function installFetchWrapper() {
  if (typeof window === 'undefined') return;
  const gw: any = window as any;
  if (!gw.__btec_fetch_original) {
    gw.__btec_fetch_original = window.fetch.bind(window);
    gw.__btec_fetch = async function (input: RequestInfo, init?: RequestInit) {
      const token = getAccessToken();
      const mergedInit: RequestInit = Object.assign({}, init || {});
      const hdrs = new Headers(mergedInit.headers || {});
      if (token) hdrs.set('Authorization', `Bearer ${token}`);
      // ensure content-type/accept defaults are preserved by request()
      mergedInit.headers = hdrs;
      return gw.__btec_fetch_original(input, mergedInit);
    };
    // replace global fetch with the wrapper
    try { window.fetch = gw.__btec_fetch; } catch (e) { /* ignore */ }
  }
}

function uninstallFetchWrapper() {
  if (typeof window === 'undefined') return;
  const gw: any = window as any;
  if (gw.__btec_fetch_original) {
    try { window.fetch = gw.__btec_fetch_original; } catch (e) { /* ignore */ }
    delete gw.__btec_fetch;
    delete gw.__btec_fetch_original;
  }
}

export function getAccessToken() {
  if (inMemoryToken) return inMemoryToken;
  if (typeof window !== 'undefined') return localStorage.getItem('access_token');
  return null;
}

function normalizeHeaders(h: any): Record<string, string> {
  const out: Record<string, string> = {};
  if (!h) return out;
  if (h instanceof Headers) {
    h.forEach((v: string, k: string) => { out[k] = v; });
    return out;
  }
  if (Array.isArray(h)) {
    h.forEach(([k, v]: any) => { out[k] = v; });
    return out;
  }
  if (typeof h === 'object') {
    Object.keys(h).forEach(k => { out[k] = (h as any)[k]; });
  }
  return out;
}

async function request(path: string, opts: RequestInit = {}) {
  const token = getAccessToken();

  const baseHeaders: Record<string, string> = { 'Content-Type': 'application/json', 'Accept': 'application/json' };
  const incoming = normalizeHeaders(opts.headers);
  const headers = Object.assign({}, baseHeaders, incoming);

  if (token) headers['Authorization'] = `Bearer ${token}`;

  const res = await fetch(`${BASE}${path}`, { ...opts, headers });
  if (res.status === 401) {
    try { setAccessToken(null); } catch (e) {}
    if (typeof window !== 'undefined') {
      // force a refresh so the app can redirect to login
      window.location.reload();
    }
    throw new Error('Unauthorized');
  }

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

  return res.json().catch(() => null);
}

const api = {
  get: (p: string, opts: RequestInit = {}) => request(p, { method: 'GET', ...opts }),
  post: (p: string, body?: any, opts: RequestInit = {}) => {
    const merged: RequestInit = { ...opts };
    if (merged.body === undefined && body !== undefined) merged.body = typeof body === 'string' ? body : JSON.stringify(body);
    return request(p, { method: 'POST', ...merged });
  },
  put: (p: string, body?: any, opts: RequestInit = {}) => {
    const merged: RequestInit = { ...opts };
    if (merged.body === undefined && body !== undefined) merged.body = typeof body === 'string' ? body : JSON.stringify(body);
    return request(p, { method: 'PUT', ...merged });
  },
  del: (p: string) => request(p, { method: 'DELETE' }),
  BASE,
  setAccessToken,
  getAccessToken,
};

export { api };
export default api;
