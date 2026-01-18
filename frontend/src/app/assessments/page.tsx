'use client';

import React, { useState } from 'react';
import dynamic from 'next/dynamic';
import { Upload, Send, AlertCircle, CheckCircle2, FileText, BarChart2 } from 'lucide-react';

// استيراد الرسم البياني بشكل ديناميكي لمنع مشاكل الهايدريشن
const InnovationRadar = dynamic(() => import('../../components/InnovationRadar'), { ssr: false });

// --- مكون عرض التقرير الآمن (Failsafe Component) ---
function AssessmentReport({ data }: { data: any }) {
  // حالة 1: البيانات غير موجودة
  if (!data) return null;

  // حالة 2: البيانات هي كائن يحتوي على نقاط القوة والتحسين (الوضع المثالي)
  if (typeof data === 'object' && (data.strengths || data.areas_for_improvement)) {
    // تحويل البيانات إلى مصفوفات دائماً لتجنب الأخطاء
    const strengths = Array.isArray(data.strengths) 
      ? data.strengths 
      : (data.strengths ? [data.strengths] : []);
      
    const areas = Array.isArray(data.areas_for_improvement) 
      ? data.areas_for_improvement 
      : (data.areas_for_improvement ? [data.areas_for_improvement] : []);

    return (
      <div className="space-y-6 text-right" dir="rtl">
        {/* نقاط القوة */}
        <div className="bg-green-50 border border-green-200 rounded-xl p-6">
          <h3 className="font-bold text-green-800 text-lg mb-3 flex items-center gap-2">
            <CheckCircle2 className="w-5 h-5" /> نقاط القوة
          </h3>
          {strengths.length > 0 ? (
            <ul className="list-disc list-inside space-y-2 text-green-900">
              {strengths.map((s: any, i: number) => <li key={i}>{typeof s === 'string' ? s : JSON.stringify(s)}</li>)}
            </ul>
          ) : (
            <p className="text-green-800 opacity-70">لا توجد نقاط قوة مسجلة.</p>
          )}
        </div>

        {/* نقاط التحسين */}
        <div className="bg-amber-50 border border-amber-200 rounded-xl p-6">
          <h3 className="font-bold text-amber-800 text-lg mb-3 flex items-center gap-2">
            <AlertCircle className="w-5 h-5" /> فرص التحسين
          </h3>
          {areas.length > 0 ? (
            <ul className="list-disc list-inside space-y-2 text-amber-900">
              {areas.map((a: any, i: number) => <li key={i}>{typeof a === 'string' ? a : JSON.stringify(a)}</li>)}
            </ul>
          ) : (
            <p className="text-amber-800 opacity-70">لا توجد نقاط تحسين مسجلة.</p>
          )}
        </div>
      </div>
    );
  }

  // حالة 3: البيانات نصية أو صيغة غير معروفة (عرض آمن)
  return (
    <div className="bg-gray-50 p-4 rounded border border-gray-200 text-right" dir="rtl">
      <h4 className="font-bold mb-2 text-gray-700">النتيجة العامة:</h4>
      <p className="text-gray-800 whitespace-pre-wrap">
        {typeof data === 'string' ? data : JSON.stringify(data, null, 2)}
      </p>
    </div>
  );
}

// --- المكون الرئيسي للصفحة ---
export default function AssessmentPage() {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [btecResult, setBtecResult] = useState<any | null>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      setError(null);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) {
      setError("الرجاء اختيار ملف.");
      return;
    }
    setLoading(true);
    setBtecResult(null);
    setError(null);

    try {
      const formData = new FormData();
      formData.append("file", file);

      // تحديد رابط السيرفر
      const apiBase = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";
      // التأكد من المسار الصحيح
      const endpoint = `${apiBase}/api/v1/btec/evaluate/file`;

      const res = await fetch(endpoint, {
        method: "POST",
        body: formData,
      });

      if (!res.ok) {
        throw new Error(`خطأ من السيرفر: ${res.status}`);
      }

      const data = await res.json();
      setBtecResult(data);
    } catch (err: any) {
      console.error(err);
      setError(err.message || "حدث خطأ أثناء الاتصال بالسيرفر");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 p-6 font-sans text-right" dir="rtl">
      <div className="max-w-4xl mx-auto space-y-8">
        
        {/* Header */}
        <div className="text-center">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">نظام تقييم BTEC الذكي (V3 Final)</h1>
          <p className="text-gray-500">تحليل المشاريع وتوليد التغذية الراجعة بالذكاء الاصطناعي</p>
        </div>

        {/* Upload Card */}
        <div className="bg-white p-8 rounded-xl shadow-sm border border-gray-200">
          <form onSubmit={handleSubmit} className="space-y-6">
            <div className="border-2 border-dashed border-gray-300 rounded-lg p-10 text-center hover:bg-blue-50 transition-colors cursor-pointer relative">
              <input 
                type="file" 
                accept=".pdf,.docx,.txt"
                onChange={handleFileChange}
                className="absolute inset-0 w-full h-full opacity-0 cursor-pointer" 
              />
              <div className="flex flex-col items-center gap-3">
                <Upload className="w-12 h-12 text-blue-500" />
                <span className="text-lg font-medium text-gray-700">
                  {file ? file.name : "اضغط هنا لرفع ملف المشروع"}
                </span>
                <span className="text-sm text-gray-400">يدعم PDF, Word, Text</span>
              </div>
            </div>

            <button 
              type="submit" 
              disabled={loading || !file} 
              className="w-full py-3 bg-blue-600 text-white rounded-lg font-bold hover:bg-blue-700 disabled:opacity-50 flex justify-center items-center gap-2 transition-all"
            >
              {loading ? "جاري التحليل..." : "بدء التحليل"}
              {!loading && <Send className="w-5 h-5" />}
            </button>
          </form>
        </div>

        {/* Error Message */}
        {error && (
          <div className="p-4 bg-red-50 text-red-700 border border-red-200 rounded-lg flex items-center gap-2">
            <AlertCircle className="w-5 h-5" /> 
            <span>{error}</span>
          </div>
        )}

        {/* Results Section */}
        {btecResult && (
          <div className="animate-in fade-in slide-in-from-bottom-4 duration-700 space-y-8">
            
            {/* 1. Radar Chart */}
            <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-200">
              <h3 className="text-xl font-bold text-gray-800 mb-6 text-center">مؤشر أداء الابتكار</h3>
              <div className="h-96 w-full flex justify-center items-center">
                 <InnovationRadar data={btecResult} />
              </div>
            </div>

            {/* 2. Detailed Report */}
            <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-200">
              <div className="flex items-center gap-2 mb-6 border-b pb-4">
                <FileText className="w-6 h-6 text-gray-600" />
                <h3 className="text-xl font-bold text-gray-800">التقرير التفصيلي</h3>
              </div>
              
              {/* تمرير البيانات للمكون الآمن */}
              <AssessmentReport data={btecResult.feedback || btecResult} />
            </div>
            
          </div>
        )}
      </div>
    </div>
  );
}