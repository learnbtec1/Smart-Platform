"use client";
import React from "react";
import { motion } from "framer-motion";
import { Cpu, Users, ShieldCheck, Zap, Activity } from "lucide-react";

interface DashboardProps {
  data: { users: number; status: string };
}

export default function NeuralDashboard({ data }: DashboardProps) {
  return (
    <div className="min-h-screen bg-[#020617] p-10 font-['Tajawal'] text-cyan-400" dir="rtl">
      {/* رأس النظام - Neural Header */}
      <div className="flex justify-between items-center border-b border-cyan-500/20 pb-8">
        <div>
          <h1 className="text-4xl font-black italic tracking-tighter text-white">
            الواجهة_<span className="text-cyan-400">العصبية</span>
          </h1>
          <p className="text-[10px] text-slate-500 mt-2 uppercase tracking-[0.5em] font-mono">
            BTEC_INTELLIGENCE_SYSTEM // v2.2.0
          </p>
        </div>
        
        <div className="flex items-center gap-6 bg-cyan-950/20 px-8 py-3 rounded-2xl border border-cyan-500/30 backdrop-blur-md">
          <motion.div 
            animate={{ opacity: [1, 0.4, 1], scale: [1, 1.2, 1] }} 
            transition={{ duration: 2, repeat: Infinity }}
            className={`w-3 h-3 rounded-full ${data.status === "ONLINE" ? "bg-green-500 shadow-[0_0_15px_rgba(34,197,94,0.6)]" : "bg-red-500"}`} 
          />
          <span className="text-xs font-black tracking-[0.2em] font-mono">{data.status}</span>
        </div>
      </div>

      {/* بطاقات البيانات الذكية - Neural Analytics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mt-16">
        {[
          { label: "الطلاب_النشطين", value: data.users, unit: "طالب", icon: Users, delay: 0.1 },
          { label: "قوة_المعالجة", value: "98.2", unit: "GHZ", icon: Zap, delay: 0.2 },
          { label: "أمان_البيانات", value: "MAX", unit: "PRO", icon: ShieldCheck, delay: 0.3 }
        ].map((item, i) => (
          <motion.div 
            key={i}
            initial={{ opacity: 0, x: 30 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: item.delay, duration: 0.5 }}
            whileHover={{ y: -5, borderColor: "rgba(34,211,238,0.5)", backgroundColor: "rgba(8,47,73,0.4)" }}
            className="p-8 bg-slate-900/40 border border-white/5 rounded-[2.5rem] backdrop-blur-2xl relative overflow-hidden group transition-all"
          >
            {/* أيقونة خلفية خافتة */}
            <div className="absolute -left-4 -bottom-4 opacity-5 group-hover:opacity-20 transition-opacity">
              <item.icon size={120} className="text-cyan-400" />
            </div>

            <div className="flex justify-between items-start relative z-10">
              <p className="text-[11px] text-slate-500 mb-4 font-bold uppercase tracking-widest">{item.label}</p>
              <item.icon size={18} className="text-cyan-500 opacity-50" />
            </div>
            
            <p className="text-6xl font-black text-white tracking-tighter relative z-10">
              {item.value}<span className="text-sm text-cyan-500 ml-3 font-medium">{item.unit}</span>
            </p>
            
            {/* خط طاقة أسفل البطاقة */}
            <div className="mt-6 h-[1px] w-full bg-slate-800 relative overflow-hidden">
              <motion.div 
                initial={{ x: "100%" }}
                animate={{ x: "-100%" }}
                transition={{ duration: 3, repeat: Infinity, ease: "linear" }}
                className="absolute h-full w-1/2 bg-gradient-to-r from-transparent via-cyan-400 to-transparent"
              />
            </div>
          </motion.div>
        ))}
      </div>

      {/* منطقة المسح العصبي - Neural Scan Area */}
      <div className="mt-12 relative">
        <div className="absolute inset-0 bg-cyan-500/5 blur-3xl rounded-full" />
        <div className="relative h-80 border border-dashed border-cyan-900/40 rounded-[4rem] flex flex-col items-center justify-center overflow-hidden bg-slate-950/40">
          
          <motion.div 
             animate={{ rotate: 360 }}
             transition={{ duration: 20, repeat: Infinity, ease: "linear" }}
             className="absolute opacity-10"
          >
            <div className="w-64 h-64 border-2 border-cyan-500 rounded-full border-t-transparent" />
          </motion.div>

          <Activity className="text-cyan-900 mb-4 animate-pulse" size={40} />
          
          <motion.p 
            animate={{ opacity: [0.2, 0.5, 0.2] }}
            transition={{ duration: 4, repeat: Infinity }}
            className="text-slate-500 italic font-medium tracking-[0.3em] uppercase text-[10px] text-center px-10 leading-loose"
          >
            جاري مسح الإشارات العصبية للابتكار... <br />
            تحديث استراتيجيات إدارة المعرفة في برنامج BTEC
          </motion.p>
          
          {/* خط المسح الليزري */}
          <motion.div 
            animate={{ top: ["0%", "100%", "0%"] }}
            transition={{ duration: 5, repeat: Infinity, ease: "easeInOut" }}
            className="absolute left-0 right-0 h-[2px] bg-cyan-500/20 shadow-[0_0_15px_rgba(34,211,238,0.5)] z-0"
          />
        </div>
      </div>

      {/* تذييل النظام */}
      <div className="mt-8 flex justify-between text-[9px] text-slate-700 font-mono tracking-widest uppercase">
        <span>Jordan_Ministry_of_Education // BTEC_Division</span>
        <span>© 2026 Innovation_Hub_v2</span>
      </div>
    </div>
  );
}