"use client";
import React, { useEffect, useState } from "react";
import Link from "next/link";
import { motion } from "framer-motion";
import { 
  User, 
  ShieldCheck, 
  Activity, 
  Home, 
  LayoutDashboard, 
  FlaskConical, 
  Settings,
  Award,
  BookOpen
} from "lucide-react";

export default function ProfilePage() {
  const [data, setData] = useState({ users: 1250, status: "ONLINE" });

  return (
    <div className="min-h-screen bg-[#000205] p-10 font-['Tajawal'] text-cyan-400" dir="rtl">
      {/* شريط التنقل العلوي المتطور */}
      <nav className="flex gap-8 border-b border-cyan-900/50 pb-6 mb-12 overflow-x-auto">
        <NavLink href="/" icon={<Home size={18} />} label="الرئيسة" />
        <NavLink href="/dashboard" icon={<LayoutDashboard size={18} />} label="لوحة التحكم" />
        <NavLink href="/simulation" icon={<FlaskConical size={18} />} label="مختبر المحاكاة" />
        <NavLink href="/profile" icon={<User size={18} />} label="الملف الشخصي" active />
      </nav>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-10">
        
        {/* بطاقة الهوية الرقمية - Profile Card */}
        <motion.div 
          initial={{ opacity: 0, scale: 0.9 }}
          animate={{ opacity: 1, scale: 1 }}
          className="lg:col-span-1 p-8 bg-slate-900/30 border border-cyan-500/20 rounded-[3rem] backdrop-blur-xl relative overflow-hidden group"
        >
          <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-transparent via-cyan-500 to-transparent opacity-50" />
          
          <div className="flex flex-col items-center text-center">
            <div className="relative mb-6">
              <div className="w-32 h-32 rounded-full border-2 border-cyan-500/30 p-2 animate-spin-slow">
                <div className="w-full h-full rounded-full border-t-4 border-cyan-400" />
              </div>
              <div className="absolute inset-0 flex items-center justify-center">
                <User size={50} className="text-white" />
              </div>
              <div className="absolute bottom-1 right-1 bg-green-500 w-5 h-5 rounded-full border-4 border-[#000205] shadow-[0_0_10px_rgba(34,197,94,0.8)]" />
            </div>

            <h2 className="text-2xl font-black text-white mb-2">د. حمزة</h2>
            <p className="text-xs text-slate-500 uppercase tracking-[0.2em] mb-6">PhD // Innovation & Knowledge Mgmt</p>
            
            <div className="grid grid-cols-2 gap-4 w-full">
              <div className="p-4 bg-cyan-950/20 rounded-2xl border border-cyan-500/10">
                <Award className="mx-auto mb-2 text-cyan-500" size={20} />
                <span className="text-[10px] block text-slate-400">الرتبة</span>
                <span className="text-xs font-bold text-white">باحث دكتوراه</span>
              </div>
              <div className="p-4 bg-cyan-950/20 rounded-2xl border border-cyan-500/10">
                <BookOpen className="mx-auto mb-2 text-cyan-500" size={20} />
                <span className="text-[10px] block text-slate-400">البرنامج</span>
                <span className="text-xs font-bold text-white">BTEC Level 3</span>
              </div>
            </div>
          </div>
        </motion.div>

        {/* قسم البيانات والنظام */}
        <div className="lg:col-span-2 space-y-8">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <StatCard 
              label="حالة بروتوكول النظام" 
              value={data.status} 
              color="text-green-400" 
              icon={<Activity className="animate-pulse" />} 
            />
            <StatCard 
              label="إشارات الطلاب المكتشفة" 
              value={data.users} 
              color="text-white" 
              icon={<ShieldCheck className="text-cyan-500" />} 
            />
          </div>

          {/* رسالة النظام الترحيبية */}
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className="p-10 border border-dashed border-cyan-900/50 rounded-[3rem] bg-cyan-950/5 relative group"
          >
            <div className="absolute -top-3 right-10 bg-[#000205] px-4 text-[10px] text-cyan-700 tracking-[0.4em] uppercase">
              System_Broadcast
            </div>
            <p className="text-slate-400 text-lg font-light leading-loose">
              مرحباً بك مجدداً يا <span className="text-cyan-400 font-bold italic">دكتور حمزة</span>. 
              النظام الآن في حالة استقرار تامة. جميع خوارزميات إدارة المعرفة تعمل بكفاءة 
              <span className="text-white font-mono mx-2">99.8%</span>. 
              البيانات جاهزة للتحليل والابتكار تحت تصرفك.
            </p>
            <div className="mt-6 flex gap-4">
              <button className="px-6 py-2 bg-cyan-500/10 border border-cyan-500/30 rounded-full text-[10px] hover:bg-cyan-500 hover:text-black transition-all">تحديث السجلات</button>
              <button className="px-6 py-2 bg-slate-800/30 rounded-full text-[10px] hover:text-white transition-all">إعدادات الأمان</button>
            </div>
          </motion.div>
        </div>

      </div>
    </div>
  );
}

// مكونات فرعية لتحسين الكود
function NavLink({ href, icon, label, active = false }: any) {
  return (
    <Link 
      href={href} 
      className={`flex items-center gap-2 text-sm transition-all pb-2 ${
        active ? "text-white border-b-2 border-cyan-400" : "text-slate-500 hover:text-cyan-400"
      }`}
    >
      {icon} <span>{label}</span>
    </Link>
  );
}

function StatCard({ label, value, color, icon }: any) {
  return (
    <motion.div 
      whileHover={{ scale: 1.02 }}
      className="p-8 bg-slate-900/20 border border-cyan-500/10 rounded-[2.5rem] backdrop-blur-md flex items-center justify-between"
    >
      <div>
        <p className="text-[10px] text-slate-500 uppercase tracking-widest mb-1">{label}</p>
        <p className={`text-4xl font-black tracking-tighter ${color}`}>{value}</p>
      </div>
      <div className="p-4 bg-cyan-950/30 rounded-2xl border border-cyan-500/20">
        {icon}
      </div>
    </motion.div>
  );
}