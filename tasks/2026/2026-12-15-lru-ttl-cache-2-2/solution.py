from collections import OrderedDict
import time

class LRUTTLCache:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = capacity
        self.cache = OrderedDict()

    def _is_expired(self, key):
        if key not in self.cache:
            return True
        _, exp = self.cache[key]
        return exp < time.time()

    def _remove_expired(self):
        now = time.time()
        expired_keys = [k for k, (_, exp) in self.cache.items() if exp < now]
        for k in expired_keys:
            del self.cache[k]

    def get(self, key: int) -> int:
        self._remove_expired()
        if key not in self.cache:
            return -1
        value, _ = self.cache[key]
        self.cache.move_to_end(key)
        return value

    def put(self, key: int, value: int, ttl: float) -> None:
        self._remove_expired()
        expiration = time.time() + max(ttl, 0)
        if key in self.cache:
            del self.cache[key]
        self.cache[key] = (value, expiration)
        self.cache.move_to_end(key)
        if len(self.cache) > self.capacity:
            # Evict least recently used (front)
            self.cache.popitem(last=False)
