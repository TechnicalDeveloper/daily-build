# LRU Cache with TTL Expiry

Build an LRU (Least Recently Used) cache that also supports time-to-live (TTL) expiry for entries.

Implement a class `LRUCache<K, V>` with the following signature:

```typescript
export class LRUCache<K, V> {
  constructor(capacity: number);
  get(key: K): V | undefined;
  set(key: K, value: V, ttlMs?: number): void;
  get size(): number;
}
```

- `capacity` is the maximum number of entries the cache can hold. It must be a non-negative integer.
- `get(key)` returns the value associated with the key if it exists and has not expired; otherwise returns `undefined`. Accessing a key marks it as most recently used.
- `set(key, value, ttlMs?)` inserts or updates the key with the given value. If `ttlMs` is provided, the entry will expire after that many milliseconds (measured from insertion/update time). If `ttlMs` is omitted, the entry never expires. If the key already exists, its value and TTL are updated, and it becomes the most recently used. If the cache is at capacity, the least recently used entry (or an expired entry) is evicted before insertion.
- The `size` getter returns the number of non-expired entries currently in the cache.

**Edge cases to respect:**

- A `ttlMs` of `0` or a negative number should cause the entry to be immediately expired (i.e., `get` will return `undefined` right after `set`).
- If `capacity` is `0`, the cache should never store anything; `set` should have no effect and `get` always returns `undefined`.
- When the cache is full, expired entries should be removed before evicting the LRU entry, to avoid evicting a still-valid entry if an expired one exists.
