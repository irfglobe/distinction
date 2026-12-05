def render(results: list) -> str:
    lines = ["=== Smarta2 Community HUD | MODE: STEADY ==="]
    for state, name, value in results:
        lines.append(f"[{state:8}] {name:20} {value:.1f}%")
    lines.append("")
    lines.append("Note: Local / simulated values for planning only.")
    return "\n".join(lines)
