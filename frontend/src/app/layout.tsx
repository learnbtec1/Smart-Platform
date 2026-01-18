import type { Metadata } from "next";
import "./globals.css";
// استيراد الموصلات والمكونات
import { Providers } from "@/components/providers";
import { Navbar } from "@/components/layout/Navbar";

export const metadata: Metadata = {
  title: "Neural Core 2200 | د. حمزة",
  description: "BTEC Educational Platform - AI Powered",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="ar" dir="rtl" suppressHydrationWarning>
      <head>
        <link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;700;900&display=swap" rel="stylesheet" />
      </head>
      {/* تأكدنا من أن الخلفية مطابقة لـ globals.css */}
      <body className="bg-[#020617] text-white antialiased min-h-screen">
        <Providers>
          <div className="relative flex min-h-screen flex-col">
            <Navbar />
            <main className="flex-1">{children}</main>
          </div>
        </Providers>
      </body>
    </html>
  );
}