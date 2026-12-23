# Token Bucket Rate Limiter

Implement a token bucket rate limiter class `TokenBucketRateLimiter` in Python 3.

**Signature:**
```python
class TokenBucketRateLimiter:
    def __init__(self, rate: float, capacity: Optional[float] = None):
        ...
    def allow(self, tokens: int = 1) -> bool:
        ...
```

**Behavior:**
- The bucket starts full (capacity tokens).
- Tokens are added continuously at the given `rate` (tokens per second), up to `capacity`.
- `allow(tokens)` returns `True` if at least `tokens` are available, and consumes them; otherwise `False`.
- Uses `time.monotonic()` for accurate elapsed time.

**Edge cases:**
- Raise `ValueError` if `rate <= 0`, `capacity <= 0`, or `tokens <= 0`.
- If `capacity` is not provided, it defaults to `rate` (allows a burst of one second's worth).
- The bucket never exceeds its capacity, even after long idle periods.
