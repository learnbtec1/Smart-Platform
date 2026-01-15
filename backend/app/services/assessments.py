def assess_question(question: str, level: str, major: str) -> dict:
    # simple deterministic placeholder used by tests
    score = 50
    advice = f"Consider adding more applied context for {major}."
    return {
        "question": question,
        "level": level,
        "major": major,
        "difficulty_score": score,
        "advice": advice,
    }
