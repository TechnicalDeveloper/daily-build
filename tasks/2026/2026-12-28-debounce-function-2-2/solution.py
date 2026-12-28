import threading

def debounce(func, wait):
    """
    Returns a debounced version of `func` that delays invoking `func` until after
    `wait` milliseconds have elapsed since the last call.

    Args:
        func: The function to debounce.
        wait: Wait time in milliseconds.

    Returns:
        A debounced function that accepts *args and **kwargs.
    """
    timer = None
    lock = threading.Lock()

    def debounced(*args, **kwargs):
        nonlocal timer
        with lock:
            if timer:
                timer.cancel()
            # Convert milliseconds to seconds for Timer
            timer = threading.Timer(wait / 1000.0, lambda: func(*args, **kwargs))
            timer.start()

    return debounced
