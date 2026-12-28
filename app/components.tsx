import Link from "next/link";
export function Header() {
  return <><div className="notice">نسخة معاينة خاصة • الاسم والأسعار والصور لم تُعتمد • لا دفع حقيقي</div>
    <header className="header"><div className="shell header-inner">
      <Link className="brand" href="/" aria-label="الصفحة الرئيسية"><span className="mark" aria-hidden="true">✳</span><span>خدمات اللياقة<small>اسم تجريبي — الشعار مطلوب</small></span></Link>
      <nav aria-label="التنقل الرئيسي"><Link href="/#services">الخدمات</Link><Link href="/#portfolio">الأعمال</Link><Link href="/#trainers">المدربات</Link><Link href="/#packages">الباقات</Link><Link href="/#contact">التواصل</Link></nav>
      <Link className="button small" href="/checkout">جرّبي الدفع <span aria-hidden="true">↗</span></Link>
    </div></header></>;
}
export function Footer() {
  return <footer className="footer"><div className="shell footer-grid"><div><div className="brand"><span className="mark" aria-hidden="true">✳</span><span>خدمات اللياقة<small>الهوية التجارية قيد الاعتماد</small></span></div><p>نموذج خاص للمراجعة، غير مخصص للنشر أو استقبال الطلبات.</p></div><div className="footer-links"><Link href="/#contact">التواصل</Link><Link href="/policies">الخصوصية والشروط والإلغاء (مطلوب اعتمادها)</Link><Link href="/checkout">الدفع التجريبي</Link></div></div></footer>;
}
export function PhotoSlot({label, className = ""}: {label: string; className?: string}) {
  return <div className={`photo-slot ${className}`} role="img" aria-label={label}><div className="photo-grid" aria-hidden="true"/><div className="slot-symbol" aria-hidden="true"><span/><span/><span/></div><div className="slot-caption">{label}<small>مكان مخصص لصورة معتمدة من العميلة</small></div></div>;
}
