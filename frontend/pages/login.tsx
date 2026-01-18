import React, { useState } from 'react';
import { useRouter } from 'next/router';
import { useAuth } from '../src/context/AuthContext';

export default function Login(): JSX.Element {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const { login } = useAuth();
    const router = useRouter();
    const [isSubmitting, setIsSubmitting] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setIsSubmitting(true);
        try {
            setError(null);
            await login(email, password);
            void router.push('/dashboard');
        } catch (err: any) {
            const msg = err?.message || 'اسم المستخدم أو كلمة المرور غير صحيحة';
            setError(msg);
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div
            style={{
                backgroundColor: '#f0f2f5',
                height: '100vh',
                display: 'flex',
                justifyContent: 'center',
                alignItems: 'center',
                fontFamily: 'Arial',
            }}
        >
            <form
                onSubmit={handleSubmit}
                style={{
                    backgroundColor: 'white',
                    padding: '40px',
                    borderRadius: '10px',
                    boxShadow: '0 4px 6px rgba(0,0,0,0.1)',
                    width: '350px',
                }}
            >
                <h2 style={{ textAlign: 'center', color: '#1a73e8' }}>منصة BTEC الذكية</h2>

                <div style={{ marginBottom: '15px' }}>
                    <label style={{ display: 'block', marginBottom: '5px' }}>البريد الإلكتروني</label>
                    <input
                        autoComplete="username"
                        type="email"
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                        required
                        style={{ width: '100%', padding: '10px', border: '1px solid #ddd', borderRadius: '5px' }}
                    />
                </div>

                <div style={{ marginBottom: '20px' }}>
                    <label style={{ display: 'block', marginBottom: '5px' }}>كلمة المرور</label>
                    <input
                        autoComplete="current-password"
                        type="password"
                        value={password}
                        onChange={(e) => setPassword(e.target.value)}
                        required
                        style={{ width: '100%', padding: '10px', border: '1px solid #ddd', borderRadius: '5px' }}
                    />
                </div>

                <button
                    disabled={isSubmitting}
                    type="submit"
                    style={{
                        width: '100%',
                        padding: '12px',
                        backgroundColor: isSubmitting ? '#9fb8ff' : '#1a73e8',
                        color: 'white',
                        border: 'none',
                        borderRadius: '5px',
                        cursor: isSubmitting ? 'default' : 'pointer',
                        fontWeight: 'bold',
                    }}
                >
                    {isSubmitting ? 'جاري التحميل...' : 'تسجيل الدخول'}
                </button>

                {error && <div style={{ marginTop: 12, color: '#dc2626' }}>{error}</div>}
            </form>
        </div>
    );
}
