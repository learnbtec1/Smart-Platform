"use client";
import React from "react";
import Link from "next/link";
import { motion } from "framer-motion";
import { Cpu, ArrowRight, Shield } from "lucide-react";

export default function Home() {
  return (
    <div className="min-h-screen bg-[#000205] text-white font-['Tajawal'] flex flex-col items-center justify-center p-6 relative overflow-hidden" dir="rtl">
      {/* خلفية تقنية خافتة */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_center,_var(--tw-gradient-stops))] from-cyan-900/20 via-transparent to-transparent opacity-50" />
      
      <motion.div 
        initial={{ opacity: 0, scale: 0.9 }}
        animate={{ opacity: 1, scale: 1 }}
        className="relative z-10 text-center"
      >
        <div className="mb-8 flex justify-center">
          <div className="p-4 bg-cyan-500/10 border border-cyan-500/20 rounded-3xl backdrop-blur-md">
            <Cpu size={60} className="text-cyan-400 animate-pulse" />
          </div>
        </div>

        <h1 className="text-5xl lg:text-7xl font-black italic mb-6 tracking-tighter">
          منصة_BTEC_<span className="text-cyan-400">الذكية</span>
        </h1>
        
        <p className="text-slate-400 text-lg lg:text-xl max-w-2xl mx-auto mb-10 leading-relaxed font-light">
          نظام إدارة المعرفة المتكامل المعتمد على الذكاء الاصطناعي لتحليل المناهج وتقييم الابتكار لدى الطلاب.
        </p>

        <Link href="/dashboard">
          <motion.button 
            whileHover={{ scale: 1.05, boxShadow: "0 0 20px rgba(34,211,238,0.4)" }}
            whileTap={{ scale: 0.95 }}
            className="bg-cyan-500 text-black px-12 py-5 rounded-2xl font-black text-lg flex items-center gap-4 mx-auto group"
          >
            <span>الدخول لمركز القيادة</span>
            <ArrowRight className="group-hover:translate-x-[-5px] transition-transform" />
          </motion.button>
        </Link>
      </motion.div>

      <div className="absolute bottom-8 text-[10px] text-slate-600 font-mono tracking-[0.3em] uppercase">
        Developed for PhD Research // Innovation & Knowledge Mgmt
      </div>
    </div>
  );
}