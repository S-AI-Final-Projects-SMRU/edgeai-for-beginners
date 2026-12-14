"""Token-budget preflight with extracted truncation responsibility (R04-T006).

Note: Whitespace splitting (``str.split()``) is a teaching approximation,
not the model's real tokenizer.
"""

from typing import List, Tuple


def preflight_baseline(text: str, budget: int) -> dict:
    """Original baseline implementation preserved for before/after equivalence."""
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


def truncate_to_budget(tokens: List[str], budget: int) -> Tuple[List[str], int, bool]:
    """Extracted named responsibility: slice tokens to budget and count removals."""
    retained_tokens = tokens[:budget]
    removed_tokens = len(tokens) - len(retained_tokens)
    truncated = removed_tokens > 0
    return retained_tokens, removed_tokens, truncated


def preflight(text: str, budget: int) -> dict:
    """Refactored preflight entrypoint delegating truncation to ``truncate_to_budget``."""
    if budget < 0:
        raise ValueError("Budget cannot be negative")

    tokens = text.split()
    retained_tokens, removed_tokens, truncated = truncate_to_budget(tokens, budget)

    return {
        "retained_tokens": retained_tokens,
        "removed_tokens": removed_tokens,
        "truncated": truncated,
    }


if __name__ == "__main__":
    print(preflight("one two three four", 3))
