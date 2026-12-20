# LRU Cache with TTL Expiry

Implement an LRU (Least Recently Used) cache with TTL (time-to-live) expiry. The cache should store key-value pairs, each with an optional TTL (in seconds). When a key is accessed (get) or updated (put), its TTL is refreshed. If the current time exceeds the TTL, the entry is considered expired and treated as absent. When the cache reaches capacity, the least recently used (oldest accessed) non-expired entry is evicted. Expired entries are also removed lazily when encountered.

**Signature:**
```python
class LRUCache:
    def __init__(self, capacity: int, default_ttl: float = 60.0):
        ...
    def get(self, key: int) -> int:
        ...
    def put(self, key: int, value: int, ttl: float = None) -> None:
        ...
```

**Edge cases to respect:**
1. If `capacity` is 0, the cache cannot hold any entries; `get` always returns -1 and `put` does nothing.
2. If a TTL is `None`, use the `default_ttl` from the constructor. If the TTL is less than or equal to 0, the entry expires immediately and is never stored.
3. Expired entries must be removed from the cache even if not accessed (i.e., `put` should clean up expired entries when needed, but can rely on lazy deletion on `get`). However, `put` must not exceed capacity by storing expired entries; it should evict the LRU non-expired entry if necessary.
