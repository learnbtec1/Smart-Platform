import React from 'react';
import withAuth from '../src/components/withAuth';
import Link from 'next/link';

function DashboardPage() {
  return (
    <main style={{ maxWidth: 960, margin: '32px auto', padding: '0 16px' }}>
      <h1 style={{ marginBottom: 8 }}>Main Dashboard</h1>
      <p style={{ color: '#666', marginBottom: 24 }}>Access core features from the cards below.</p>

      <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap' }}>
        <Link href="/virtual-tutor" style={{ border: '1px solid #e5e7eb', padding: 16, borderRadius: 8, minWidth: 200, textAlign: 'center' }}>
          <div>
            <h3>Virtual Tutor</h3>
            <p>Interactive AI tutor and learning assistant.</p>
          </div>
        </Link>

        <Link href="/learning-materials" style={{ border: '1px solid #e5e7eb', padding: 16, borderRadius: 8, minWidth: 200, textAlign: 'center' }}>
          <div>
            <h3>Learning Materials</h3>
            <p>Browse and manage course materials.</p>
          </div>
        </Link>

        <Link href="/assessments" style={{ border: '1px solid #e5e7eb', padding: 16, borderRadius: 8, minWidth: 200, textAlign: 'center' }}>
          <div>
            <h3>Assessments</h3>
            <p>Create and review assessments.</p>
          </div>
        </Link>
      </div>
    </main>
  );
}

export default withAuth(DashboardPage);
