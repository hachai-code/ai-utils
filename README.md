# ai-utils

Small, reusable utilities for working with AI APIs across projects.

First utility: **token cost tracking**. Give it a model name and a token count;
it knows the price and keeps a running total.

## Usage

```python
from ai_utils import UsageTracker

tracker = UsageTracker()
for batch in batches:
    result = client.embed(batch, model="voyage-4")
    tracker.record("voyage-4", result.total_tokens)

print(tracker.summary())   # e.g. "538,912 tokens, $0.0323"
```

`record()` logs each call to the `ai_utils` logger at INFO and returns that
call's cost. To see the per-call logs, configure logging in your app:

```python
import logging
logging.basicConfig(level=logging.INFO)
```

Prices live in `PRICES` (USD per million tokens) in `ai_utils/cost.py` — add
models there as you use them.

## Install (as a path dependency)

From another uv project:

```bash
uv add --editable ../ai-utils
```
# ai-utils
