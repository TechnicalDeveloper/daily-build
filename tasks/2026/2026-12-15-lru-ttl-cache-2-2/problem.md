# LRU Cache with TTL Expiry

Build an LRU (Least Recently Used) cache with TTL (time-to-live) expiry. The cache has a fixed capacity and evicts the least recently used item when full. Items expire after a given TTL (in seconds) and are considered invalid once expired.

Signature:
- `LRUTTLCache(capacity: int)` – initialize cache with max number of items.
- `get(key: int) -> int` – return the value if key exists and not expired, otherwise return -1.
- `put(key: int, value: int, ttl: float) -> None` – insert or update key with value and TTL. If the cache is full, evict the least recently used (including expired items). Updating an existing key resets its TTL and marks it as most recently used.

Edge cases to respect:
1. Expired items must be treated as missing and should not count toward capacity after cleanup.
2. Negative or zero TTL should cause the item to be considered expired immediately.
3. The LRU order should be updated on both `get` and `put`; expired items should be removed lazily but must be purged before capacity eviction.
