import test from "node:test";
import assert from "node:assert";
import { LRUCache } from "./solution";

test("basic set and get", () => {
  const cache = new LRUCache<string, number>(2);
  cache.set("a", 1);
  cache.set("b", 2);
  assert.strictEqual(cache.get("a"), 1);
  assert.strictEqual(cache.get("b"), 2);
  assert.strictEqual(cache.get("c"), undefined);
});

test("eviction when full", () => {
  const cache = new LRUCache<string, number>(2);
  cache.set("a", 1);
  cache.set("b", 2);
  cache.get("a"); // mark a as most recent
  cache.set("c", 3); // evicts b
  assert.strictEqual(cache.get("a"), 1);
  assert.strictEqual(cache.get("b"), undefined);
  assert.strictEqual(cache.get("c"), 3);
});

test("TTL expiry on get", () => {
  const cache = new LRUCache<string, number>(10);
  cache.set("a", 1, 50);
  assert.strictEqual(cache.get("a"), 1);
  setTimeout(() => {
    assert.strictEqual(cache.get("a"), undefined);
  }, 60);
});

test("update existing key resets TTL and moves to MRU", () => {
  const cache = new LRUCache<string, number>(2);
  cache.set("a", 1, 1000);
  cache.set("b", 2, 1000);
  // Access a to make it MRU
  cache.get("a");
  // Update a with short TTL, should still be MRU and new TTL
  cache.set("a", 10, 30);
  // Wait 40ms to ensure a expires, b is now LRU
  setTimeout(() => {
    assert.strictEqual(cache.get("a"), undefined);
    // b should still be there
    assert.strictEqual(cache.get("b"), 2);
    // Now a is gone, b is MRU; adding c should evict nothing (size 1)
    cache.set("c", 3);
    assert.strictEqual(cache.get("b"), 2);
    assert.strictEqual(cache.get("c"), 3);
  }, 40);
});

test("negative TTL causes immediate expiry", () => {
  const cache = new LRUCache<string, number>(10);
  cache.set("a", 1, -1);
  assert.strictEqual(cache.get("a"), undefined);
});

test("capacity zero never stores", () => {
  const cache = new LRUCache<string, number>(0);
  cache.set("a", 1);
  assert.strictEqual(cache.get("a"), undefined);
  assert.strictEqual(cache.size, 0);
});
