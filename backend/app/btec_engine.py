# Minimal stub for btec_engine used by tests and monkeypatch targets


def evaluate_text(text: str, model: str = "default") -> dict:
    # Return a neutral low-similarity result; tests monkeypatch this when needed.
    return {"similarity": 0.0, "levenshtein_ratio": 0.0}


# also expose a text_evaluator object for tests that patch that attribute
class TextEvaluator:
    @staticmethod
    def evaluate_text(text: str, model: str = "default") -> dict:
        return evaluate_text(text, model)


text_evaluator = TextEvaluator()
