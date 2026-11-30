# Debounce and Throttle

Implement two functions: `debounce(func, wait)` and `throttle(func, wait)`. Both return a new function that wraps `func` with specific call-limiting behavior.

- `debounce`: When the wrapped function is called, it schedules a delayed execution of `func` after `wait` seconds. If the wrapped function is called again before that delay elapses, the previous timer is canceled and a new one is set, so `func` is only invoked after the last call and a quiet period of `wait` seconds.
- `throttle`: The wrapped function invokes `func` at most once every `wait` seconds. Calls made during the wait period are ignored (no trailing call).

Both functions use `threading.Timer` and `time.monotonic` internally.

Edge cases:
1. `wait` can be zero; debounce should execute on the next tick (practically immediate), throttle should execute on every call.
2. Multiple calls to a debounced function must never execute `func` more than once for a burst of calls.
3. When a throttled function is called exactly after `wait` seconds, it must execute.
