# Retry Policy with Exponential Backoff

Implement `retry_with_backoff(func, *, max_retries=3, base_delay=0.1, max_delay=60.0, exceptions=(Exception,), backoff_factor=2.0, sleep=time.sleep)`.

The function calls `func` with no arguments and returns its result. If `func` raises an exception matching `exceptions`, wait `base_delay * backoff_factor ** (attempt - 1)` seconds (capped at `max_delay`) and retry. `attempt` is 1 for the first retry. It retries up to `max_retries` times after the first failure; if the final attempt still raises, re-raise the last exception. Any exception not matching `exceptions` propagates immediately. The `sleep` callable is used to wait and defaults to `time.sleep`.

Edge cases to respect:
- `max_retries=0` means call `func` exactly once and do not retry.
- Delays must follow exponential growth and be capped by `max_delay`.
- The `sleep` callable must be used for every wait so tests can observe delays without sleeping.
