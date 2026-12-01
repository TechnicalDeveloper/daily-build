# Retry Policy with Exponential Backoff

Implement a retry policy with exponential backoff. The policy will retry a callable when it raises an exception, up to a maximum number of retries, with increasing delay between attempts.

Create a class `RetryPolicy` with the following signature:

```python
class RetryPolicy:
    def __init__(self, max_retries=3, base_delay=1.0, backoff_factor=2.0, max_delay=30.0):
        ...
    def run(self, func, *args, **kwargs):
        ...
```

- `max_retries`: total number of retries after the first attempt (so total calls = max_retries + 1).
- `base_delay`: delay before the first retry.
- `backoff_factor`: multiplier applied to the delay after each retry.
- `max_delay`: cap for any computed delay.
- `run` should call `func` with given args/kwargs. If it raises an exception, wait (using `time.sleep`) and then retry. If it still fails after `max_retries` retries, the last exception is propagated.

Edge cases to respect:
- If `max_retries` is 0, no retries are performed and the original exception propagates immediately.
- The delay for the nth retry (where n = 0-based index among retries) is `min(max_delay, base_delay * (backoff_factor ** n))`.
- If the function succeeds on any attempt, its return value is returned immediately.
- If the function raises a `KeyboardInterrupt` or `SystemExit`, do not retry; let it propagate immediately.
