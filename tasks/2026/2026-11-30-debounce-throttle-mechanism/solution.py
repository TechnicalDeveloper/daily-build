import threading
import time

def debounce(func, wait):
    """Return a debounced version of func."""
    lock = threading.Lock()
    timer = None

    def wrapper(*args, **kwargs):
        nonlocal timer
        def call_func():
            with lock:
                func(*args, **kwargs)
        with lock:
            if timer:
                timer.cancel()
            timer = threading.Timer(wait, call_func)
            timer.start()
    return wrapper

def throttle(func, wait):
    """Return a throttled version of func."""
    lock = threading.Lock()
    last_time = 0

    def wrapper(*args, **kwargs):
        nonlocal last_time
        with lock:
            now = time.monotonic()
            if now - last_time >= wait:
                last_time = now
                func(*args, **kwargs)
    return wrapper
