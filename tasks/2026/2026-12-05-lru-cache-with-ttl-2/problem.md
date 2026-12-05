# LRU Cache with TTL Expiry

## What to build

Implement an LRU cache with time-to-live (TTL) expiry in TypeScript.

The cache stores key/value pairs. It supports:
- `get(key)` returns the value if the key exists and has not expired, otherwise `undefined` and removes the entry if it exists but expired.
- `put(key, value)` stores a value with a fresh TTL. If the key already exists, its value and TTL are updated, and its recency is refreshed. If the cache is at capacity after inserting, first discard expired entries, then evict the least recently used entry.

TTL is measured from insertion/update time; a `get` does not extend TTL.

## Signature

```ts
export class LRUTTL<K, V> {
  constructor(capacity: number, ttlMs: number)
  get(key: K): V | undefined
  put(key: K, value: V): void
}
```

## Edge cases

- Expired entries must never be returned by `get`, and should be removed from the cache.
- `put` with an existing key resets its TTL and moves it to the most-recently-used position.
- When the cache is full, expired entries are purged before evicting valid least-recently-used entries.
