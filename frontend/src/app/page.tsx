"use client";
import React from "react";
import Link from "next/link";
import { motion } from "framer-motion";
import { Cpu, ArrowLeft, ShieldCheck, Activity } from "lucide-react";

export default function Home() {
  return (
    <div className="min-h-[calc(100vh-64px)] flex items-center justify-center p-6 relative overflow-hidden font-['Tajawal']" dir="rtl">
      
      {/* تأثير الزجاج - Glass Panel */}
      <motion.div 
        initial={{ opacity: 0, scale: 0.95 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.5 }}
        className="glass-panel max-w-3xl w-full text-center space-y-8 py-16 px-10 border-primary/20 relative z-10"
      >
        {/* أيقونة المحرك الذكي */}
        <div className="flex justify-center mb-4">
          <div className="p-5 bg-primary/10 rounded-full ring-2 ring-primary/30 shadow-[0_0_30px_rgba(34,211,238,0.2)]">
            <Cpu size={50} className="text-primary animate-pulse" />
          </div>
        </div>

        {/* العنوان الرئيسي للمشروع */}
        <div className="space-y-4">
          <h1 className="text-5xl lg:text-6xl font-black tracking-tighter text-white">
            نظام <span className="text-primary uppercase italic">BTEC Nexus</span>
          </h1>
          <p className="text-muted-foreground text-lg lg:text-xl font-light leading-relaxed max-w-xl mx-auto">
            منصة إدارة المعرفة الرقمية لتعزيز الإبداع والابتكار 
            ضمن برنامج التحول للرقمنة في وزارة التربية والتعليم.
          </p>
        </div>

        {/* الروابط التفاعلية */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pt-6">
          <Link href="/dashboard">
            <motion.button 
              whileHover={{ scale: 1.02, backgroundColor: "hsl(var(--primary))", color: "black" }}
              className="w-full py-4 border-2 border-primary text-primary font-black rounded-2xl transition-all flex items-center justify-center gap-2 group"
            >
              <ArrowLeft className="group-hover:-translate-x-1 transition-transform" />
              <span>لوحة التحكم العصبية</span>
            </motion.button>
          </Link>

          <Link href="/assessments">
            <motion.button 
              whileHover={{ scale: 1.02 }}
              className="w-full py-4 bg-white/5 border border-white/10 text-white font-bold rounded-2xl hover:bg-white/10 transition-all flex items-center justify-center gap-2"
            >
              <ShieldCheck size={20} className="text-primary" />
              <span>نظام التقييمات الذكي</span>
            </motion.button>
          </Link>
        </div>

        {/* حالة النظام للباحث */}
        <div className="pt-8 border-t border-white/5 flex items-center justify-center gap-4 text-[10px] text-muted-foreground uppercase tracking-[0.3em]">
          <div className="flex items-center gap-2">
            <Activity size={14} className="text-green-500" />
            <span>Core Active</span>
          </div>
          <div className="w-1 h-1 bg-white/20 rounded-full" />
          <span>PhD-Project v2.0</span>
        </div>
      </motion.div>

      {/* لمسة خلفية إضافية */}
      <div className="absolute top-1/4 left-1/4 w-64 h-64 bg-primary/5 blur-[100px] rounded-full -z-0" />
      <div className="absolute bottom-1/4 right-1/4 w-64 h-64 bg-purple-500/5 blur-[100px] rounded-full -z-0" />
    </div>
  );
}