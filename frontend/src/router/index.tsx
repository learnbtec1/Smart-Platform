import { createBrowserRouter } from "react-router-dom";
import AppLayout from "@/layout/AppLayout";

// استيراد الصفحات
import Login from "../../pages"; // لأن index.tsx هو الصفحة الرئيسية داخل pages
import Dashboard from "../../pages/dashboard";
// Note: other pages (upload, results, students, assignments) not present in this workspace

export const router = createBrowserRouter([
  // صفحة تسجيل الدخول
  { path: "/login", element: <Login /> },

  // الصفحة الرئيسية (الداشبورد)
  {
    path: "/",
    element: (
      <AppLayout>
        <Dashboard />
      </AppLayout>
    ),
  },

  // Additional pages were omitted from this workspace snapshot.
]);