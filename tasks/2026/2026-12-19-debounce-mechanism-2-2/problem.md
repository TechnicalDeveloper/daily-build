# Debounce Function

Implement a debounce mechanism. Create a function `debounce(func, wait)` that takes a function `func` and a wait time in seconds, and returns a new function that delays the invocation of `func` until `wait` seconds have elapsed since the last time the returned function was called. If the returned function is called again before the wait period ends, the previous pending invocation is cancelled and the timer resets. The returned function must preserve arguments and keyword arguments, and should only execute the latest call's arguments.

Signature: `def debounce(func: Callable, wait: float) -> Callable`

Edge cases:
- The debounced function should not execute immediately when called.
- Multiple rapid calls within the wait window should trigger only one execution, using the arguments of the last call.
- Calls spaced apart by more than the wait time should execute independently.
- The implementation must support both positional and keyword arguments.
