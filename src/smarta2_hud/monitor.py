def check_state(name: str, value: float, threshold: float = 80.0) -> str:
    """Return NOMINAL or ELEVATED. No overclaiming, just a threshold check."""
    if value >= threshold:
        return "ELEVATED"
    return "NOMINAL"

def summarise(metrics: dict) -> list:
    results = []
    for name, value in metrics.items():
        results.append((check_state(name, value), name, value))
    return results
