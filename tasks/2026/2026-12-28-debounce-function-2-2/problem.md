# Debounce Function

Implement a `debounce` function that takes a function and a wait time in milliseconds, and returns a debounced version. The debounced function postpones execution until after `wait` milliseconds have elapsed since the last time it was called. If called again before that time, the timer resets.

**Signature:** `debounce(func: Callable, wait: int) -> Callable`

The returned function should accept any positional and keyword arguments and pass them to `func` when it eventually executes.

**Edge cases to handle:**
- Multiple rapid calls should only trigger `func` once, after the last call.
- Arguments and keyword arguments must be preserved.
- The timer should be reset on each call.
- Ensure the solution works with standard library only (use `threading.Timer`).
