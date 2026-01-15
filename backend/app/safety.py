def evaluate_safety(data: dict) -> dict:
    steps = data.get("steps", [])
    # If any step is explicitly failed -> critical
    for s in steps:
        if s.get("safety_ok") is False:
            return {"status": "Critical Failure", "reason": "safety_failed"}
    # If any step is skipped -> critical
    for s in steps:
        if s.get("skipped"):
            return {"status": "Critical Failure", "reason": "skipped"}
    return {"status": "OK"}
