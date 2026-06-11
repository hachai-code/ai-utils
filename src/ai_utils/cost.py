"""Token-based cost tracking for AI API calls.

Prices are USD per million tokens. Add models as you use them — keeping the
table here means callers just pass a model name and a token count.
"""

import logging

# Libraries shouldn't configure logging handlers; the app that imports us does.
# A NullHandler keeps us quiet until then.
logger = logging.getLogger("ai_utils")
logger.addHandler(logging.NullHandler())

# USD per 1,000,000 tokens. Source: Voyage pricing docs (verified 2026-06).
PRICES = {
    "voyage-4-large": 0.12,
    "voyage-4": 0.06,
    "voyage-4-lite": 0.02,
    "voyage-3.5": 0.06,
    "voyage-3.5-lite": 0.02,
    "voyage-3-large": 0.18,
}


def cost(model: str, tokens: int) -> float:
    """List-price USD for processing `tokens` with `model`."""
    return tokens / 1_000_000 * PRICES[model]


class UsageTracker:
    """Accumulates token usage across calls and logs the running cost.

    Each `record` logs that call and adds to the totals, so a long job (e.g.
    embedding a corpus batch by batch) ends with one summary of what it spent.
    """

    def __init__(self) -> None:
        self.total_tokens = 0
        self.total_cost = 0.0

    def record(self, model: str, tokens: int) -> float:
        spent = cost(model, tokens)
        self.total_tokens += tokens
        self.total_cost += spent
        logger.info("%s: %s tokens ($%.4f)", model, f"{tokens:,}", spent)
        return spent

    def summary(self) -> str:
        return f"{self.total_tokens:,} tokens, ${self.total_cost:.4f}"
