def preflight(text: str, budget: int) -> dict:
    """Check whitespace-token length against a configured budget.

    Note: Whitespace splitting (``str.split()``) is a deterministic teaching
    approximation, not a real model tokenizer.

    Boundary decision:
        - ``budget < 0``: invalid; raises ``ValueError``.
        - ``len(tokens) <= budget``: fits within budget (``truncated=False``).
        - ``len(tokens) > budget``: exceeds budget (``truncated=True``).
    """
    if budget < 0:
        raise ValueError("Budget cannot be negative")

    tokens = text.split()
    retained_tokens = tokens[:budget]
    removed_tokens = len(tokens) - len(retained_tokens)
    truncated = removed_tokens > 0

    return {
        "retained_tokens": retained_tokens,
        "removed_tokens": removed_tokens,
        "truncated": truncated,
    }


if __name__ == "__main__":
    fixtures = [
        ("Smallest valid (empty)", "", 3),
        ("Exact boundary (fits)", "one two three", 3),
        ("One over boundary (truncates)", "one two three four", 3),
        ("Zero budget boundary", "one two", 0),
    ]

    for label, text, budget in fixtures:
        print(f"{label}: {preflight(text, budget)}")

    try:
        preflight("one two", -1)
    except ValueError as exc:
        print(f"Smallest invalid (budget=-1): ValueError: {exc}")
