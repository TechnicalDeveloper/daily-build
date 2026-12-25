# Memoization Decorator

Implement a decorator `memoize` that caches the results of a function based on its arguments. The decorator should return a wrapper that, when called with the same arguments, returns the cached result without re-executing the function. The wrapper should have a `cache` attribute that is a dictionary mapping argument keys to results. 

Signature: `def memoize(func): ...` returns a wrapper with a `cache` attribute.

Edge cases to respect:
1. The function may accept keyword arguments; the order of keyword arguments should not affect the cache.
2. All arguments (positional and keyword) must be hashable; if a non-hashable argument is passed, raise a `TypeError`.
3. The cache should store results for each unique set of arguments.
