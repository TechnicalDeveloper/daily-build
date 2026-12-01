import time

class RetryPolicy:
    def __init__(self, max_retries=3, base_delay=1.0, backoff_factor=2.0, max_delay=30.0):
        if max_retries < 0:
            raise ValueError("max_retries must be non-negative")
        if base_delay < 0:
            raise ValueError("base_delay must be non-negative")
        if backoff_factor <= 0:
            raise ValueError("backoff_factor must be positive")
        if max_delay < 0:
            raise ValueError("max_delay must be non-negative")
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.backoff_factor = backoff_factor
        self.max_delay = max_delay

    def run(self, func, *args, **kwargs):
        attempt = 0
        while True:
            try:
                return func(*args, **kwargs)
            except (KeyboardInterrupt, SystemExit):
                raise
            except Exception:
                if attempt >= self.max_retries:
                    raise
                delay = min(self.max_delay, self.base_delay * (self.backoff_factor ** attempt))
                time.sleep(delay)
                attempt += 1
