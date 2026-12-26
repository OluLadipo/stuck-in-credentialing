"""When should a person check an AI answer? A starter rule by Olu Ladipo.

Free to copy and adapt. Example only: not compliance-approved.
Use made-up data while you experiment.
"""

HIGH_STAKES = {"license", "sanctions", "medication"}  # edit for your work


def route(field, on_file, source, ai_says_match, confidence, threshold=0.90):
    """Return (decision, reason). Decisions: 'human' or 'auto'."""
    if source is None:
        return "human", "No primary source to compare against."
    same = on_file.strip().lower() == source.strip().lower()
    if field.lower() in HIGH_STAKES:
        return "human", "High stakes: confidence cannot skip review."
    if ai_says_match != same:
        return "human", "The AI disagrees with a direct comparison."
    if not same:
        return "human", "The record and the source differ."
    if confidence < threshold:
        return "human", "Confidence is below the threshold."
    return "auto", "Low stakes, exact match, confident."


if __name__ == "__main__":
    examples = [
        ("license", "Active, 2027", "Expired 2026", True, 0.98),
        ("tax id", "4410", "4410", True, 0.95),
        ("address", "14 Dock St", "40 Dock St", True, 0.97),
    ]
    for example in examples:
        print(example[0], "->", *route(*example))
