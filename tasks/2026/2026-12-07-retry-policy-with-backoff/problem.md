# Retry Policy with Backoff

Implement a retry decorator with exponential backoff.

Define a function `retry(max_attempts=3, base_delay=0.1, backoff_factor=2, exceptions=(Exception,), jitter=False)` that returns a decorator. The decorator wraps a callable and retries it on exceptions that match `exceptions`. Between attempts, sleep for `base_delay * (backoff_factor ** attempt)` seconds, where `attempt` is the current attempt number (starting from 0). If `jitter` is True, sleep for a random value between 0 and that delay (using `random.uniform(0, delay)`).

If `max_attempts` is less than 1, `base_delay` <= 0, or `backoff_factor` < 1, raise `ValueError`. If all attempts fail, raise the exception from the last attempt.

Edge cases:
- The wrapper must preserve the original function's name and docstring (use `functools.wraps`).
- Only exceptions matching the `exceptions` tuple are retried; others propagate immediately.
- When `max_attempts=1`, no sleeps occur.
