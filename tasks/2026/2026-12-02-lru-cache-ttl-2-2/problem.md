# LRU Cache with TTL Expiry

Implement an LRU (Least Recently Used) cache that also supports time-to-live (TTL) expiration. The cache should store key-value pairs with an optional TTL, evict the least recently used item when capacity is exceeded, and remove items that have expired.

Signature: `class LRUCacheTTL` with methods:
- `__init__(self, capacity: int)` – initializes cache with max capacity.
- `get(self, key)` – returns the value if present and not expired, else `-1`.
- `put(self, key, value, ttl=None)` – inserts or updates a key. `ttl` is in seconds; if `None` or omitted, the entry never expires. If `ttl <= 0`, the entry is treated as immediately expired and not stored.

Edge cases to respect:
- Calling `get` on an expired key should remove it and return `-1`.
- When the cache is full, evict the least recently used item, but first remove any expired entries to free space.
- Updating an existing key resets its TTL and marks it as most recently used.
- Keys with `ttl <= 0` should not be stored; if existing, they are removed.
