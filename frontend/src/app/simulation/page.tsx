'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { 
  Database, 
  Cpu, 
  BookOpen, 
  Layout, 
  Send, 
  CheckCircle2, 
  AlertCircle,
  LogOut,
  FileText,
  BarChart3
} from 'lucide-react';

export default function SimulationDashboard() {
  const [stats, setStats] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const router = useRouter();
  
  const [answer, setAnswer] = useState('');
  const [gradeResult, setGradeResult] = useState<any>(null);
  const [grading, setGrading] = useState(false);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await fetch('http://localhost:8000/api/v1/btec-resources');
        const data = await res.json();
        setStats(data.curriculum_analysis);
        setLoading(false);
      } catch (err) {
        console.error("Error connecting to backend", err);
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const handleGrade = async () => {
    setGrading(true);
    setGradeResult(null);
    try {
      const res = await fetch('http://localhost:8000/api/v1/ai-grade', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          student_id: "Demo-User",
          unit_name: "Unit 1: Business Environment",
          submission_text: answer
        })
      });
      const result = await res.json();
      setGradeResult(result);
    } catch (err) {
      alert("خطأ: تأكد أن السيرفر يعمل على المنفذ 8000");
    } finally {
      setGrading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#f8fafc] font-['Tajawal']" dir="rtl">
      {/* Navbar الاحترافي */}
      <nav className="bg-white border-b border-slate-200 px-8 py-4 flex justify-between items-center sticky top-0 z-50">
        <div className="flex items-center gap-3">
          <div className="bg-[#1e3a8a] p-2 rounded-lg text-white">
            <Cpu size={24} />
          </div>
          <div>
            <h1 className="text-xl font-black text-[#1e3a8a]">MetaLearn Pro</h1>
            <p className="text-[10px] text-slate-400 font-bold uppercase tracking-widest">BTEC Intelligence Engine</p>
          </div>
        </div>
        
        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2 px-3 py-1 bg-emerald-50 rounded-full border border-emerald-100">
            <span className="w-2 h-2 bg-emerald-500 rounded-full animate-pulse"></span>
            <span className="text-[11px] font-bold text-emerald-700">الذكاء الاصطناعي: متصل</span>
          </div>
          <button 
            onClick={() => router.push('/')} 
            className="flex items-center gap-2 text-slate-400 hover:text-red-600 transition-colors text-sm font-bold"
          >
            <LogOut size={18} /> خروج
          </button>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto p-8 grid grid-cols-1 lg:grid-cols-12 gap-8">
        
        {/* العمود الجانبي: إحصائيات المعرفة */}
        <div className="lg:col-span-4 space-y-6">
          <div className="bg-white rounded-[2rem] p-8 shadow-sm border border-slate-100">
            <h2 className="text-lg font-black text-slate-800 mb-6 flex items-center gap-2">
              <Database className="text-[#1e3a8a]" size={20} /> قاعدة المعرفة الرقمية
            </h2>
            
            {loading ? (
              <div className="flex flex-col items-center py-10 gap-3">
                <div className="w-8 h-8 border-4 border-[#1e3a8a] border-t-transparent rounded-full animate-spin"></div>
                <p className="text-slate-400 text-sm">جاري تحليل المناهج...</p>
              </div>
            ) : stats ? (
              <div className="space-y-6 animate-in fade-in duration-700">
                <div className="p-6 bg-blue-50 rounded-3xl border border-blue-100 group hover:bg-blue-600 transition-all duration-300">
                  <div className="text-4xl font-black text-[#1e3a8a] group-hover:text-white transition-colors">
                    {stats.Levels["L3 Grade 12"] || 0}
                  </div>
                  <div className="text-xs font-bold text-blue-400 group-hover:text-blue-100 uppercase mt-1">ملفات المستوى الثالث (L3)</div>
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div className="p-4 bg-slate-50 rounded-2xl border border-slate-100">
                    <div className="text-xl font-black text-slate-800">{stats.Types["PDF Books"] || 0}</div>
                    <div className="text-[10px] font-bold text-slate-400 uppercase">الكتب الدراسية</div>
                  </div>
                  <div className="p-4 bg-slate-50 rounded-2xl border border-slate-100">
                    <div className="text-xl font-black text-slate-800">{stats.Types["Presentations"] || 0}</div>
                    <div className="text-[10px] font-bold text-slate-400 uppercase">عروض تقديمية</div>
                  </div>
                </div>

                <div className="bg-slate-900 text-white p-4 rounded-2xl flex items-center gap-4">
                  <BarChart3 className="text-blue-400" size={24} />
                  <div>
                    <div className="text-xs opacity-60">تم فحص وتحليل</div>
                    <div className="text-sm font-bold">{stats.Structure.length} مصدراً تعليمياً</div>
                  </div>
                </div>
              </div>
            ) : (
              <div className="text-center py-10">
                <AlertCircle className="mx-auto text-red-400 mb-2" />
                <p className="text-red-500 text-sm font-bold">فشل الاتصال بقاعدة البيانات</p>
              </div>
            )}
          </div>
        </div>

        {/* القسم الرئيسي: محاكاة التقييم */}
        <div className="lg:col-span-8">
          <div className="bg-white rounded-[2.5rem] p-8 shadow-sm border border-slate-100 h-full flex flex-col">
            <div className="flex justify-between items-center mb-8 pb-4 border-b border-slate-50">
              <h2 className="text-xl font-black text-slate-800 flex items-center gap-2">
                <FileText className="text-purple-600" size={24} /> محاكاة التقييم الذكي
              </h2>
              <span className="text-[10px] font-black bg-purple-50 text-purple-600 px-3 py-1 rounded-full uppercase">BTEC Unit 1: Business Env</span>
            </div>
            
            <p className="text-slate-500 text-sm mb-4 leading-relaxed">
              قم بكتابة إجابتك أدناه حول تأثير البيئة الاقتصادية على استراتيجيات الأعمال. سيقوم محرك AI بمقارنة إجابتك بمعايير نجاح BTEC (Pass/Merit/Distinction).
            </p>

            <textarea 
              className="w-full flex-1 bg-slate-50 border border-slate-200 rounded-3xl p-6 text-slate-800 placeholder:text-slate-300 focus:ring-2 focus:ring-[#1e3a8a] focus:bg-white focus:outline-none transition-all resize-none text-lg mb-6 shadow-inner"
              placeholder="اكتب إجابتك هنا للتحليل..."
              value={answer}
              onChange={(e) => setAnswer(e.target.value)}
            ></textarea>

            <button 
              onClick={handleGrade}
              disabled={grading || !answer}
              className="w-full py-5 bg-[#1e3a8a] hover:bg-blue-800 text-white rounded-[1.5rem] font-black text-lg transition-all shadow-lg shadow-blue-100 flex items-center justify-center gap-3 disabled:opacity-50"
            >
              {grading ? (
                <>
                  <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                  جاري التحليل...
                </>
              ) : (
                <>
                  <Send size={20} /> إرسال للتقييم والتحليل
                </>
              )}
            </button>

            {gradeResult && (
              <div className={`mt-8 p-8 rounded-[2rem] border-r-8 animate-in slide-in-from-top-4 duration-500 ${
                gradeResult.grade.includes("Distinction") ? "bg-emerald-50 border-r-emerald-500" :
                gradeResult.grade.includes("Merit") ? "bg-blue-50 border-r-blue-500" :
                "bg-amber-50 border-r-amber-500"
              }`}>
                <div className="flex items-center gap-3 mb-4">
                  <CheckCircle2 className={
                    gradeResult.grade.includes("Distinction") ? "text-emerald-500" : "text-blue-500"
                  } size={28} />
                  <h3 className="text-2xl font-black text-slate-800">النتيجة: {gradeResult.grade}</h3>
                </div>
                <div className="p-4 bg-white/60 rounded-2xl text-slate-600 leading-loose text-sm italic">
                  " {gradeResult.ai_feedback} "
                </div>
              </div>
            )}
          </div>
        </div>

      </div>
    </div>
  );
}