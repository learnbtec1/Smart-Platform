"""BTEC evaluation utilities.

This module provides simple, deterministic evaluation helpers used by tests
and by the API endpoints. `evaluate_innovation` returns a structured JSON
with English keys and Arabic human feedback.
"""

from typing import Dict


def evaluate_text(text: str, model: str = "default") -> dict:
    return {"similarity": 0.0, "levenshtein_ratio": 0.0}


class TextEvaluator:
    @staticmethod
    def evaluate_text(text: str, model: str = "default") -> dict:
        return evaluate_text(text, model)


text_evaluator = TextEvaluator()


def evaluate_innovation(student_text: str) -> Dict:
    """Evaluate student project on 5 BTEC entrepreneurship criteria.

    Returns a dict with English keys and Arabic feedback strings.
    Scores are 0-20 per criterion, total_score is sum (0-100).
    """
    if not isinstance(student_text, str):
        student_text = str(student_text or "")

    txt = student_text.lower()

    kws = {
        "originality": ["original", "innov", "novel", "أصالة", "جديد", "ابتكار", "repurpose", "reuse", "إعادة استخدام"],
        "feasibility": ["prototype", "implementation", "plan", "قابل", "تنفيذ", "prototyp"],
        "market_value": ["market", "sale", "customers", "revenue", "سوق", "بيع", "سوقية"],
        "scalability": ["scale", "scalab", "expand", "توسع", "قابلية التوسع", "نمو"],
        "entrepreneurial_mindset": ["business model", "business", "model", "entrepren", "team", "community", "ريادة", "مشروع", "مبادرة"],
    }

    def score_for(key: str) -> int:
        keys = kws.get(key, [])
        if not keys:
            return 0
        count = sum(1 for k in keys if k in txt)
        frac = count / max(1, len(keys))
        score = int(round(frac * 20))
        length = len(txt.split())
        if length > 200:
            score = min(20, score + 2)
        elif length > 80:
            score = min(20, score + 1)
        return score

    originality = score_for("originality")
    feasibility = score_for("feasibility")
    market_value = score_for("market_value")
    scalability = score_for("scalability")
    entrepreneurial_mindset = score_for("entrepreneurial_mindset")

    total_score = originality + feasibility + market_value + scalability + entrepreneurial_mindset

    strengths_parts = []
    improve_parts = []

    def add_strength(cond, text):
        if cond:
            strengths_parts.append(text)

    def add_improve(cond, text):
        if cond:
            improve_parts.append(text)

    add_strength(originality >= 12, "الأصالة: العمل يظهر أفكارًا مبتكرة أو تكييفًا ذا قيمة للتقنيات/المواد.")
    add_improve(originality <= 8, "الأصالة: ابحث عن طرق لتمييز الفكرة عن الحلول القائمة وإضافة عناصر جديدة واضحة.")

    add_strength(feasibility >= 12, "القابلية للتنفيذ: يوجد خطة تنفيذية أو نموذج أولي واضح ودليل على الجدوى.")
    add_improve(feasibility <= 8, "القابلية للتنفيذ: ضع خطة خطوات قابلة للقياس، تجارب أولية، وتقديرات موارد.")

    add_strength(market_value >= 12, "القيمة السوقية: الفكرة تستهدف حاجة حقيقية أو جمهور محتمل واضح.")
    add_improve(market_value <= 8, "القيمة السوقية: قم بتحليل السوق، ووصف العملاء المستهدفين وقيمة المنتج لهم.")

    add_strength(scalability >= 12, "الاستدامة/التوسع: توجد أفكار لزيادة النطاق أو تكرار الحل بتكاليف منخفضة.")
    add_improve(scalability <= 8, "الاستدامة/التوسع: قدّم نموذجًا لكيفية التوسع والمصادر المطلوبة لذلك.")

    add_strength(entrepreneurial_mindset >= 12, "العقلية الريادية: يظهر تفكير تجاري، نموذج عمل أو خطة لتوليد دخل.")
    add_improve(entrepreneurial_mindset <= 8, "العقلية الريادية: طوّر نموذج عمل واضح وخططًا للتسويق والشراكات.")

    strengths = " ".join(strengths_parts) if strengths_parts else "لا توجد نقاط قوة بارزة محددة."
    areas_for_improvement = " ".join(improve_parts) if improve_parts else "لا توجد ملاحظات كبيرة للتحسين؛ استمر في التطوير."

    scores = {
        "originality": originality,
        "feasibility": feasibility,
        "market_value": market_value,
        "scalability": scalability,
        "entrepreneurial_mindset": entrepreneurial_mindset,
    }
    lowest = min(scores, key=scores.get)
    recommendations_map = {
        "originality": "نصيحة: قم بعصف أفكار مركز مع المستخدمين المحليين لتوليد عناصر مميزة وفعلية لاختبارها بسرعة.",
        "feasibility": "نصيحة: صمم تجربة صغيرة أو نموذج أولي وبروتوكول اختبار لتقييم الجوانب الفنية والموارد.",
        "market_value": "نصيحة: أجرِ مقابلات مع عملاء محتملين، واحسب سعرًا تخيليًا وتكاليفًا تقريبية لإثبات القيمة.",
        "scalability": "نصيحة: اطّرح خريطة نمو من 1→100 مستخدم وكيف تقلل التكلفة لكل وحدة أثناء التوسع.",
        "entrepreneurial_mindset": "نصيحة: اعدّ ملخصًا لنموذج العمل وخطة إيرادات أولية مع التزامات زمنية واضحة.",
    }

    recommendation = recommendations_map.get(lowest, "نصيحة عامة: واصل تطوير النموذج، اختبر مبكرًا، واطلب ملاحظات من المستخدمين.")

    return {
        "originality": originality,
        "feasibility": feasibility,
        "market_value": market_value,
        "scalability": scalability,
        "entrepreneurial_mindset": entrepreneurial_mindset,
        "total_score": total_score,
        "qualitative_feedback": {
            "strengths": strengths,
            "areas_for_improvement": areas_for_improvement,
        },
        "recommendation": recommendation,
    }
