
def preflight(text, budget):
    # Reject negative token budgets
    if budget < 0:
        raise ValueError("Budget cannot be negative")

    # Convert text into whitespace-separated tokens
    tokens = text.split()

    # Retain tokens within the budget
    retained_tokens = tokens[:budget]

    # Count tokens that were removed
    removed_tokens = len(tokens) - len(retained_tokens)

    # Check whether truncation happened
    truncated = removed_tokens > 0

    # Return the result
    return {
        "retained_tokens": retained_tokens,
        "removed_tokens": removed_tokens,
        "truncated": truncated
    }


if __name__ == "__main__":
    text = "one two three four"
    budget = 3

    result = preflight(text, budget)

    print(result)


   