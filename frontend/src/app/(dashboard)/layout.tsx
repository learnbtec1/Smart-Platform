"use client";
import React from "react";
import { motion, AnimatePresence } from "framer-motion";

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <section className="min-h-screen bg-[#000205] relative overflow-hidden font-['Tajawal']" dir="rtl">
      
      {/* التأثيرات الخلفية - Neural Background Elements */}
      <div className="absolute inset-0 z-0">
        {/* شبكة تقنية خافتة */}
        <div className="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/carbon-fibre.png')] opacity-10" />
        
        {/* توهج أزرق جانبي */}
        <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-cyan-900/20 blur-[120px] rounded-full" />
        <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-blue-900/10 blur-[120px] rounded-full" />
      </div>

      {/* إطار النظام الذكي - System Border Frame */}
      <div className="absolute inset-4 border border-cyan-900/20 rounded-[3rem] pointer-events-none z-10">
        <div className="absolute top-0 left-1/2 -translate-x-1/2 w-32 h-[2px] bg-cyan-500/40 shadow-[0_0_10px_rgba(34,211,238,0.5)]" />
        <div className="absolute bottom-0 left-1/2 -translate-x-1/2 w-32 h-[2px] bg-cyan-500/40 shadow-[0_0_10px_rgba(34,211,238,0.5)]" />
      </div>

      {/* المحتوى الفعلي - Actual Page Content */}
      <motion.div 
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
        className="relative z-20"
      >
        {children}
      </motion.div>

      {/* خط مسح متحرك بسيط لتعزيز الهوية التقنية */}
      <div className="fixed inset-0 pointer-events-none z-50 overflow-hidden opacity-[0.03]">
        <motion.div 
          animate={{ y: ["0%", "100%"] }}
          transition={{ duration: 8, repeat: Infinity, ease: "linear" }}
          className="w-full h-[2px] bg-cyan-400 shadow-[0_0_20px_cyan]"
        />
      </div>

    </section>
  );
}