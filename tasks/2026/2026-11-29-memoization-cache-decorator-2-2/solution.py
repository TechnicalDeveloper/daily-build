from collections import OrderedDict
import functools

def memoize(maxsize=128):
    """Return a decorator that memoizes a function's results using LRU."""
    def decorator(func):
        cache = OrderedDict()
        hits = 0
        misses = 0

        if maxsize <= 0:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                nonlocal misses
                key = args + tuple(sorted(kwargs.items()))
                try:
                    hash(key)
                except TypeError:
                    raise TypeError("All arguments must be hashable to use memoize")
                misses += 1
                return func(*args, **kwargs)
        else:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                nonlocal hits, misses
                key = args + tuple(sorted(kwargs.items()))
                try:
                    hash(key)
                except TypeError:
                    raise TypeError("All arguments must be hashable to use memoize")
                if key in cache:
                    hits += 1
                    cache.move_to_end(key)
                    return cache[key]
                misses += 1
                result = func(*args, **kwargs)
                if len(cache) >= maxsize:
                    cache.popitem(last=False)
                cache[key] = result
                return result

        def cache_clear():
            nonlocal hits, misses
            cache.clear()
            hits = 0
            misses = 0

        def cache_info():
            return {
                'hits': hits,
                'misses': misses,
                'maxsize': maxsize,
                'currsize': len(cache)
            }

        wrapper.cache_clear = cache_clear
        wrapper.cache_info = cache_info
        return wrapper
    return decorator
