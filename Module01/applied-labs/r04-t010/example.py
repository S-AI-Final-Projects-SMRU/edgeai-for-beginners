"""Deterministic token-budget preflight check (R04-T010).

Note: Whitespace splitting (``str.split()``) is a teaching approximation,
not the model's real subword tokenizer.
"""


def preflight(text: str, budget: int) -> dict:
    """Check whitespace-token length against a configured budget."""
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
    print(preflight("one two three four", 3))
