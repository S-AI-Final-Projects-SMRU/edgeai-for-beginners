"""Token-budget preflight baseline (R04-T006).

Note: Whitespace splitting (``str.split()``) is a teaching approximation,
not the model's real tokenizer.
"""


def preflight_baseline(text: str, budget: int) -> dict:
    """Baseline implementation: validate budget, split, truncate, and report."""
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


def preflight(text: str, budget: int) -> dict:
    """Public preflight entrypoint."""
    return preflight_baseline(text, budget)


if __name__ == "__main__":
    print(preflight("one two three four", 3))
