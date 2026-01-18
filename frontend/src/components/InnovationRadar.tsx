
"use client";

import React, { useMemo } from "react";
import {
  Chart as ChartJS,
  RadialLinearScale,
  PointElement,
  LineElement,
  Filler,
  Tooltip,
  Legend,
} from "chart.js";
import { Radar } from "react-chartjs-2";

ChartJS.register(RadialLinearScale, PointElement, LineElement, Filler, Tooltip, Legend);

type APIResponse = {
  originality?: number | string;
  feasibility?: number | string;
  market_value?: number | string;
  scalability?: number | string;
  entrepreneurial_mindset?: number | string;
  total_score?: number | string;
  feedback?: any;
};

// دالة مساعدة: تحويل القيمة إلى رقم وضبطها ضمن 0..20
function toScore(v: unknown): number {
  const n = typeof v === "string" ? Number(v) : (typeof v === "number" ? v : 0);
  if (Number.isNaN(n)) return 0;
  return Math.max(0, Math.min(20, n));
}

export default function InnovationRadar({ data }: { data: APIResponse | null }) {
  if (!data) return null;

  // نحسب القيم بأمان (حتى لو كانت نصوصًا أو ناقصة)
  const values = useMemo(() => {
    return [
      toScore(data.originality),
      toScore(data.feasibility),
      toScore(data.market_value),
      toScore(data.scalability),
      toScore(data.entrepreneurial_mindset),
    ];
  }, [data]);

  const labels = ["الأصالة", "القابلية للتطبيق", "القيمة السوقية", "قابلية التوسع", "العقلية الريادية"];

  const chartData = {
    labels,
    datasets: [
      {
        label: "تقييم الابتكار (0-20)",
        data: values,
        backgroundColor: "rgba(59,130,246,0.2)",
        borderColor: "rgba(59,130,246,1)",
        borderWidth: 2,
        pointBackgroundColor: "rgba(59,130,246,1)",
        pointBorderColor: "#fff",
        pointHoverBackgroundColor: "#fff",
        pointHoverBorderColor: "rgba(59,130,246,1)",
      },
    ],
  };

  const options = {
    scales: {
      r: {
        angleLines: { color: "rgba(0, 0, 0, 0.1)" },
        grid: { color: "rgba(0, 0, 0, 0.1)" },
        suggestedMin: 0,
        suggestedMax: 20,
        ticks: {
          stepSize: 5,
          color: "#374151",
          backdropColor: "transparent",
          font: { size: 10, family: "Cairo, sans-serif" },
        },
        pointLabels: {
          color: "#1f2937",
          font: { size: 14, family: "Cairo, sans-serif", weight: "700" },
        },
      },
    },
    plugins: {
      legend: { display: false },
      tooltip: {
        enabled: true,
        titleFont: { family: "Cairo, sans-serif" },
        bodyFont: { family: "Cairo, sans-serif" },
      },
    },
    responsive: true,
    maintainAspectRatio: false,
  } as any;

  // (اختياري) عرض توصية بشكل آمن إن رغبت:
  const feedbackNode = (() => {
    const fb = (data as APIResponse).feedback;
    if (!fb) return null;
    if (typeof fb === "string") return <div className="whitespace-pre-line">{fb}</div>;
    if (typeof fb?.recommendation === "string") {
      return <div className="whitespace-pre-line">{fb.recommendation}</div>;
    }
    // عرض JSON منسق للديباغ فقط—لا نمرر Object مباشرة
    return (
      <pre className="text-xs bg-gray-50 p-2 rounded whitespace-pre-wrap">
        {JSON.stringify(fb, null, 2)}
      </pre>
    );
  })();

  return (
    <div className="w-full h-full min-h-[400px] flex flex-col items-center justify-center">
      <div className="relative w-full h-[350px] md:h-[400px]">
        <Radar data={chartData} options={options} />
      </div>

      {feedbackNode && (
        <div className="mt-4 text-sm text-slate-700 w-full max-w-xl">
          <strong className="block mb-1">التوصية:</strong>
          {feedbackNode}
        </div>
      )}
    </div>
  );
}
