import time
import random
from functools import wraps

def retry(max_attempts=3, base_delay=0.1, backoff_factor=2, exceptions=(Exception,), jitter=False):
    if max_attempts < 1:
        raise ValueError("max_attempts must be >= 1")
    if base_delay <= 0:
        raise ValueError("base_delay must be > 0")
    if backoff_factor < 1:
        raise ValueError("backoff_factor must be >= 1")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exc = e
                    if attempt == max_attempts - 1:
                        break
                    delay = base_delay * (backoff_factor ** attempt)
                    if jitter:
                        delay = random.uniform(0, delay)
                    time.sleep(delay)
            raise last_exc
        return wrapper
    return decorator
