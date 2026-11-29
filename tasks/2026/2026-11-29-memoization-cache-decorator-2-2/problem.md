# Memoization with LRU Cache

Build a `memoize` decorator that caches a function's return values based on its arguments. The cache should be bounded to a maximum number of entries (`maxsize`). When the cache is full, the least recently used entry should be evicted (LRU policy). The decorator should support functions with positional and keyword arguments, but all arguments must be hashable; if an unhashable argument is passed, raise `TypeError`. The returned wrapper should expose two methods:

- `cache_clear()` – clears the cache.
- `cache_info()` – returns a dict with keys `hits`, `misses`, `maxsize`, and `currsize`.

Signature: `memoize(maxsize=128)`.

Edge cases:
- The decorator must preserve the original function's name and docstring.
- If `maxsize <= 0`, the function should not cache anything; every call is a miss.
- Positional and keyword arguments are considered different keys even if they map to the same call.

The implementation must use only the standard library.
