from collections import OrderedDict
import functools
import threading

def memoize(maxsize=128):
    """LRU caching decorator factory.

    Args:
        maxsize: Maximum number of entries to keep in the cache.
                 If None, the cache is unbounded. If 0, no caching.

    Returns:
        A decorator that caches the result of the wrapped function.
    """
    if maxsize is not None and maxsize < 0:
        raise ValueError("maxsize must be non-negative or None")

    def decorator(func):
        cache = OrderedDict()
        lock = threading.Lock()

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Build a hashable key from arguments. If unhashable, TypeError will be raised.
            try:
                key = args + tuple(sorted(kwargs.items()))
                hash(key)  # explicitly test hashability
            except TypeError:
                raise TypeError("memoize: arguments are not hashable") from None

            if maxsize == 0:
                return func(*args, **kwargs)

            with lock:
                if key in cache:
                    # Move to end to mark as recently used
                    cache.move_to_end(key)
                    return cache[key]

                result = func(*args, **kwargs)

                # Only cache successful results (exceptions propagate)
                cache[key] = result
                if maxsize is not None:
                    while len(cache) > maxsize:
                        cache.popitem(last=False)
                return result

        return wrapper
    return decorator
