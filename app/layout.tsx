import type { Metadata } from "next";
import "./globals.css";
export const metadata: Metadata = {
  title: "خدمات اللياقة | نموذج عرض",
  description: "نموذج أولي عربي لخدمات اللياقة. جميع البيانات غير المعتمدة موضحة.",
  robots: { index: false, follow: false },
};
export default function Layout({ children }: Readonly<{children: React.ReactNode}>) {
  return <html lang="ar" dir="rtl"><body><a className="skip" href="#main">انتقل إلى المحتوى</a>{children}</body></html>;
}
