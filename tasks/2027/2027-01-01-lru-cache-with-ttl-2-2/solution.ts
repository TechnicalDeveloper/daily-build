export class LRUCache<K, V> {
  private capacity: number;
  private map: Map<K, { value: V; expiresAt: number | null }>;

  constructor(capacity: number) {
    if (capacity < 0) {
      throw new Error("Capacity must be non-negative");
    }
    this.capacity = capacity;
    this.map = new Map();
  }

  get(key: K): V | undefined {
    const entry = this.map.get(key);
    if (!entry) return undefined;
    if (this.isExpired(entry)) {
      this.map.delete(key);
      return undefined;
    }
    // Move to end to mark as recently used
    this.map.delete(key);
    this.map.set(key, entry);
    return entry.value;
  }

  set(key: K, value: V, ttlMs?: number): void {
    const expiresAt = ttlMs === undefined ? null : Date.now() + ttlMs;

    if (this.map.has(key)) {
      // Update existing key, mark as recently used
      this.map.delete(key);
      this.map.set(key, { value, expiresAt });
      return;
    }

    // Purge expired entries before eviction
    this.purgeExpired();

    if (this.capacity === 0) return;

    if (this.map.size >= this.capacity) {
      // Evict the oldest (first key)
      const oldestKey = this.map.keys().next().value as K;
      this.map.delete(oldestKey);
    }

    this.map.set(key, { value, expiresAt });
  }

  get size(): number {
    this.purgeExpired();
    return this.map.size;
  }

  private isExpired(entry: { value: V; expiresAt: number | null }): boolean {
    return entry.expiresAt !== null && entry.expiresAt <= Date.now();
  }

  private purgeExpired(): void {
    const now = Date.now();
    for (const [key, entry] of this.map) {
      if (entry.expiresAt !== null && entry.expiresAt <= now) {
        this.map.delete(key);
      }
    }
  }
}
