'use client';
/* @ts-nocheck */

import React from 'react';
import InnovationRadar from '../../src/components/InnovationRadar';
import { HelpCircle, BookOpen, BarChart2, Send, AlertCircle, CheckCircle2 } from 'lucide-react';

export default function AssessmentPage() {
  const [file, setFile] = React.useState<File | null>(null);
  const [major, setMajor] = React.useState('');
  const [level, setLevel] = React.useState('');
  const [loading, setLoading] = React.useState(false);
  const [error, setError] = React.useState<string | null>(null);
  const [btecResult, setBtecResult] = React.useState<any | null>(null);

  function handleFileChange(e: React.ChangeEvent<HTMLInputElement>) {
    setError(null);
    const f = e.target.files?.[0] || null;
    setFile(f);
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError(null);

    if (!file) {
      setError('الرجاء اختيار ملف PDF أو DOCX لتحليله.');
      return;
    }

    setLoading(true);
    try {
      const form = new FormData();
      form.append('file', file);

      const apiBase = (process.env.NEXT_PUBLIC_API_URL as string) || 'http://127.0.0.1:8000';
      const res = await fetch(`${apiBase.replace(/\/$/, '')}/api/v1/btec/evaluate/file`, {
        method: 'POST',
        body: form,
      });

      if (!res.ok) {
        const json = await res.json().catch(() => null);
        const message = json?.detail || json?.message || (await res.text()) || `Request failed: ${res.status}`;
        throw new Error(message);
      }

      const data = await res.json();
      setBtecResult(data);
    } catch (err: any) {
      setError(err?.message || 'حدث خطأ غير متوقع.');
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className='min-h-screen bg-gray-50 p-8' dir='rtl'>
      <div className='max-w-2xl mx-auto bg-white rounded-xl shadow-lg p-6'>
        <h1 className='text-2xl font-bold text-blue-800 mb-6'>تقييم مشروع الطالب</h1>

        <form onSubmit={handleSubmit} className='space-y-4'>
          <div>
            <label className='block text-gray-700 mb-2'>ارفاق الملف</label>
            <div className='flex items-center gap-3'>
              <HelpCircle className='w-6 h-6 text-muted-foreground' />
              <input type='file' accept='.pdf,.docx' onChange={handleFileChange} />
              {file && <span className='text-sm text-muted-foreground'>{file.name}</span>}
            </div>
          </div>

          <div className='grid grid-cols-2 gap-4'>
            <div>
              <label className='block text-sm font-medium text-card-foreground mb-2'>المادة / التخصص</label>
              <div className='flex items-center gap-2'>
                <BookOpen className='w-5 h-5 flex-shrink-0 text-muted-foreground' />
                <input value={major} onChange={(e) => setMajor(e.target.value)} className='flex-1 rounded-md border border-input bg-transparent p-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-ring' placeholder='مثال: إدارة الأعمال' />
              </div>
            </div>

            <div>
              <label className='block text-sm font-medium text-card-foreground mb-2'>المستوى المستهدف</label>
              <div className='flex items-center gap-2'>
                <BarChart2 className='w-5 h-5 flex-shrink-0 text-muted-foreground' />
                <input value={level} onChange={(e) => setLevel(e.target.value)} className='flex-1 rounded-md border border-input bg-transparent p-2 text-sm shadow-sm focus:outline-none focus:ring-2 focus:ring-ring' placeholder='سهل | متوسط | صعب' />
              </div>
            </div>
          </div>

          <div className='flex items-center gap-3 pt-4'>
            <button type='submit' disabled={loading} className='w-full inline-flex items-center justify-center gap-2 px-6 py-2.5 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-60'>
              {loading ? 'جاري التحليل...' : 'تحليل الملف'}
            </button>
          </div>
        </form>

        {error && (
          <div className='mt-6 p-4 rounded-md bg-red-50 text-red-700 flex items-start gap-3'>
            <AlertCircle className='w-5 h-5 flex-shrink-0 mt-0.5' />
            <p className='text-sm'>{error}</p>
          </div>
        )}

        {btecResult && (
          <div className='mt-8 p-6 bg-blue-50 rounded-xl border border-blue-100'>
            <h3 className='text-lg font-semibold mb-4 flex items-center gap-2'>
              <CheckCircle2 className='w-5 h-5 text-green-600' /> نتائج تقييم الابتكار
            </h3>
            <div className='grid md:grid-cols-2 gap-4'>
              <InnovationRadar scores={btecResult} feedback={btecResult.qualitative_feedback} />
              <div>
                <h4 className='font-semibold mb-2'>التعليقات النوعية</h4>
                <pre className='whitespace-pre-line text-sm text-slate-800'>{JSON.stringify(btecResult.qualitative_feedback, null, 2)}</pre>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
