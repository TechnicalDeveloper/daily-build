import test from 'node:test';
import assert from 'node:assert';
import { LRUTTL } from './solution';

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

test('stores and retrieves values until capacity is reached', () => {
  const cache = new LRUTTL<string, number>(2, 1000);
  cache.put('a', 1);
  cache.put('b', 2);

  assert.strictEqual(cache.get('a'), 1);
  assert.strictEqual(cache.get('b'), 2);
  assert.strictEqual(cache.get('missing'), undefined);
});

test('evicts the least recently used entry when over capacity', () => {
  const cache = new LRUTTL<string, number>(2, 1000);
  cache.put('a', 1);
  cache.put('b', 2);
  assert.strictEqual(cache.get('a'), 1);

  cache.put('c', 3);

  assert.strictEqual(cache.get('b'), undefined);
  assert.strictEqual(cache.get('a'), 1);
  assert.strictEqual(cache.get('c'), 3);
});

test('expired entries are not returned and are removed', async () => {
  const cache = new LRUTTL<string, number>(2, 20);
  cache.put('a', 1);
  assert.strictEqual(cache.get('a'), 1);

  await sleep(30);

  assert.strictEqual(cache.get('a'), undefined);
});

test('updating an existing key resets its ttl and recency', async () => {
  const cache = new LRUTTL<string, number>(2, 100);
  cache.put('a', 1);
  await sleep(40);
  cache.put('a', 10);
  await sleep(40);

  assert.strictEqual(cache.get('a'), 10);

  await sleep(80);
  assert.strictEqual(cache.get('a'), undefined);
});

test('expired entries are purged before valid LRU eviction', async () => {
  const cache = new LRUTTL<string, number>(3, 100);
  cache.put('a', 1);
  await sleep(30);
  cache.put('b', 2);
  await sleep(30);
  cache.put('c', 3);
  await sleep(20);
  assert.strictEqual(cache.get('a'), 1);
  await sleep(30);

  cache.put('d', 4);

  assert.strictEqual(cache.get('b'), 2);
  assert.strictEqual(cache.get('c'), 3);
  assert.strictEqual(cache.get('d'), 4);
  assert.strictEqual(cache.get('a'), undefined);
});
