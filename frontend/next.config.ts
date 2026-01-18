import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // تمكين التجاوز المؤقت لفحص TypeScript و ESLint أثناء البناء
  typescript: {
    ignoreBuildErrors: true,
  },
  eslint: {
    ignoreDuringBuilds: true,
  },
};

export default nextConfig;