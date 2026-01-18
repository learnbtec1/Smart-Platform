import React from 'react';
import { useAuth } from '../context/AuthContext';
import Router from 'next/router';

export default function LogoutButton() {
  const { logout, user } = useAuth();
  if (!user) return null;
  function handle() {
    logout();
    Router.push('/login');
  }
  return (
    <button onClick={handle} style={{ padding: '6px 10px' }}>
      تسجيل الخروج
    </button>
  );
}
