import inspect

def memoize(func):
    cache = {}
    sig = inspect.signature(func)

    def wrapper(*args, **kwargs):
        try:
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()
        except TypeError as e:
            raise TypeError("Invalid arguments") from e

        # Create a hashable key from bound arguments
        try:
            key = frozenset(bound.arguments.items())
            hash(key)
        except TypeError:
            raise TypeError("All arguments must be hashable")

        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]

    wrapper.cache = cache
    return wrapper
