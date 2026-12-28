export const services = [
  { name: "التدريب بالبدلة", description: "مساحة لعرض تفاصيل التدريب بالبدلة وطريقة تقديمه بعد اعتمادها.", tag: "البدلة", art: "suit" },
  { name: "التدريب الاعتيادي", description: "مساحة لشرح نوع التمارين ومدتها والفئات المناسبة بعد الاعتماد.", tag: "التدريب", art: "regular" },
  { name: "فنون قتالية للأطفال", description: "كاراتيه / تايكوندو — الاسم النهائي والأعمار والتفاصيل بحاجة إلى تأكيد.", tag: "الأطفال", art: "kids" },
] as const;
export const packages = [
  { id: "8", sessions: 8, duration: "شهر واحد" },
  { id: "18", sessions: 18, duration: "شهران" },
  { id: "32", sessions: 32, duration: "ثلاثة أشهر" },
] as const;
export const providers = [
  { id: "tabby", label: "تابي (Tabby)" },
  { id: "tamara", label: "تمارا (Tamara)" },
  { id: "gateway", label: "بوابة الدفع الأخرى (غير محددة)" },
] as const;
export const outcomes = [
  { id: "success", label: "نجاح تجريبي", message: "تمت محاكاة نجاح الدفع فقط. لم يُخصم أي مبلغ ولم تتفعّل أي باقة." },
  { id: "declined", label: "رفض تجريبي", message: "تمت محاكاة رفض الدفع. لم تُنشأ أي معاملة." },
  { id: "cancelled", label: "إلغاء تجريبي", message: "تمت محاكاة الإلغاء. يمكنك العودة لاختيار الباقة." },
] as const;
