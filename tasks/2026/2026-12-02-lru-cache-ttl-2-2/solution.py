import time
from collections import OrderedDict

class LRUCacheTTL:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()  # key -> (value, expiry_timestamp or None)

    def _is_expired(self, key):
        if key not in self.cache:
            return True
        expiry = self.cache[key][1]
        if expiry is None:
            return False
        return time.time() > expiry

    def _cleanup_expired(self):
        for key in list(self.cache.keys()):
            if self._is_expired(key):
                del self.cache[key]

    def get(self, key):
        if key not in self.cache:
            return -1
        if self._is_expired(key):
            del self.cache[key]
            return -1
        self.cache.move_to_end(key)
        return self.cache[key][0]

    def put(self, key, value, ttl=None):
        if ttl is not None and ttl <= 0:
            # Remove existing key if present
            if key in self.cache:
                del self.cache[key]
            return

        expiry = time.time() + ttl if ttl is not None else None

        if key in self.cache:
            if self._is_expired(key):
                del self.cache[key]
            else:
                self.cache[key] = (value, expiry)
                self.cache.move_to_end(key)
                return

        # Clean expired entries to free space
        self._cleanup_expired()

        # Insert new or previously expired key
        if len(self.cache) >= self.capacity:
            # Evict least recently used (first in OrderedDict)
            self.cache.popitem(last=False)

        self.cache[key] = (value, expiry)
