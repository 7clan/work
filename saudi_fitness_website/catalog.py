"""Unconfirmed public catalog and pure, stateless demo validation."""
PACKAGES = (
    {"id": "8", "sessions": 8, "duration": "شهر واحد"},
    {"id": "18", "sessions": 18, "duration": "شهران"},
    {"id": "32", "sessions": 32, "duration": "ثلاثة أشهر"},
)
PROVIDERS = (
    {"id": "tabby", "label": "تابي (Tabby)"},
    {"id": "tamara", "label": "تمارا (Tamara)"},
    {"id": "gateway", "label": "بوابة الدفع الأخرى (غير محددة)"},
)
OUTCOMES = (
    {"id": "success", "label": "نجاح تجريبي",
     "message": "تمت محاكاة نجاح الدفع فقط. لم يُخصم أي مبلغ ولم تتفعّل أي باقة."},
    {"id": "declined", "label": "رفض تجريبي",
     "message": "تمت محاكاة الرفض. لم تُنشأ أي معاملة."},
    {"id": "cancelled", "label": "إلغاء تجريبي",
     "message": "تمت محاكاة الإلغاء. يمكنك العودة لاختيار الباقة."},
)

def demo_context(query):
    """query maps known names to lists; repeated/unknown values fail closed."""
    def choose(key, options):
        values = query.get(key, [])
        if len(values) != 1:
            return None
        return next((item for item in options if item["id"] == values[0]), None)

    package = choose("package", PACKAGES)
    provider = choose("provider", PROVIDERS)
    outcome = choose("result", OUTCOMES)
    invalid = (
        ("package" in query and not package)
        or ("provider" in query and not provider)
        or ("result" in query and not (outcome and package and provider))
    )
    return {
        "packages": PACKAGES, "providers": PROVIDERS, "outcomes": OUTCOMES,
        "selected_package": package, "selected_provider": provider,
        "selected_outcome": None if invalid else outcome, "invalid": bool(invalid),
    }
