import time

class TokenBucketRateLimiter:
    def __init__(self, rate: float, capacity: float = None):
        if rate <= 0:
            raise ValueError("rate must be positive")
        if capacity is None:
            capacity = rate
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.rate = float(rate)
        self.capacity = float(capacity)
        self.tokens = self.capacity
        self.last = time.monotonic()

    def allow(self, tokens: int = 1) -> bool:
        if tokens <= 0:
            raise ValueError("tokens must be positive")
        self._refill()
        if self.tokens >= tokens:
            self.tokens -= tokens
            return True
        return False

    def _refill(self):
        now = time.monotonic()
        delta = now - self.last
        self.tokens = min(self.capacity, self.tokens + delta * self.rate)
        self.last = now
