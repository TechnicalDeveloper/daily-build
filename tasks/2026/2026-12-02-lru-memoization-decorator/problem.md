# LRU Caching Decorator

Implement a memoization decorator with LRU (Least Recently Used) eviction policy. The decorator should cache the results of a function for given arguments, and when the cache exceeds a maximum size, the least recently used entry is evicted. The decorator must handle unhashable arguments gracefully by raising a `TypeError`. The cache must not store results when the function raises an exception. Provide a decorator factory `memoize(maxsize=128)` that returns a decorator. The decorated function should preserve the original function's metadata (e.g., `__name__`, `__doc__`).

Signature: `def memoize(maxsize=128):`

Edge cases to respect:
- If `maxsize` is `None`, the cache is unbounded (default `maxsize=128`).
- If `maxsize` is `0`, no caching should occur; each call executes the original function.
- If arguments are unhashable (e.g., lists, dictionaries), raise a `TypeError` with a clear message.
- Exceptions from the original function must propagate and not be cached.
