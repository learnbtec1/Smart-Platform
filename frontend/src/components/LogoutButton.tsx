import React from 'react';
import { useAuth } from '../context/AuthContext';
import Router from 'next/router';

export default function LogoutButton() {
  const { logout, isAuthenticated } = useAuth();
  if (!isAuthenticated) return null;
  function handle() {
    logout();
    Router.push('/login');
  }
  return (
    <button onClick={handle} style={{ padding: '6px 10px' }}>
      Logout
    </button>
  );
}
