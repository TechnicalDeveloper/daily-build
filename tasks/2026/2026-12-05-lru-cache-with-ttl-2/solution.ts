type CacheEntry<V> = {
  value: V;
  expiresAt: number;
};

export class LRUTTL<K, V> {
  private readonly capacity: number;
  private readonly ttlMs: number;
  private readonly cache = new Map<K, CacheEntry<V>>();

  constructor(capacity: number, ttlMs: number) {
    if (!Number.isFinite(capacity) || capacity <= 0) {
      throw new Error('capacity must be a positive finite number');
    }
    if (!Number.isFinite(ttlMs) || ttlMs <= 0) {
      throw new Error('ttlMs must be a positive finite number');
    }
    this.capacity = Math.floor(capacity);
    this.ttlMs = ttlMs;
  }

  get(key: K): V | undefined {
    const entry = this.cache.get(key);
    if (entry === undefined) {
      return undefined;
    }

    if (entry.expiresAt <= Date.now()) {
      this.cache.delete(key);
      return undefined;
    }

    this.cache.delete(key);
    this.cache.set(key, entry);
    return entry.value;
  }

  put(key: K, value: V): void {
    const expiresAt = Date.now() + this.ttlMs;

    if (this.cache.has(key)) {
      this.cache.delete(key);
    }

    this.cache.set(key, { value, expiresAt });

    if (this.cache.size > this.capacity) {
      this.purgeExpired();

      while (this.cache.size > this.capacity) {
        const first = this.cache.keys().next();
        if (first.done) {
          break;
        }
        this.cache.delete(first.value);
      }
    }
  }

  private purgeExpired(): void {
    const now = Date.now();
    for (const [key, entry] of this.cache) {
      if (entry.expiresAt <= now) {
        this.cache.delete(key);
      }
    }
  }
}
