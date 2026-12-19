import threading

def debounce(func, wait):
    timer = None

    def debounced(*args, **kwargs):
        nonlocal timer

        def call():
            nonlocal timer
            timer = None
            func(*args, **kwargs)

        if timer is not None:
            timer.cancel()
        timer = threading.Timer(wait, call)
        timer.start()

    return debounced
