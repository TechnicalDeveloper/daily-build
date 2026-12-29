import test from 'node:test';
import assert from 'node:assert';
import { chunk } from './solution';

test('splits an array into fixed-size chunks', () => {
  assert.deepStrictEqual(chunk([1, 2, 3, 4, 5, 6], 2), [[1, 2], [3, 4], [5, 6]]);
});

test('keeps the final partial chunk', () => {
  assert.deepStrictEqual(chunk(['a', 'b', 'c', 'd', 'e'], 2), [['a', 'b'], ['c', 'd'], ['e']]);
});

test('returns an empty array for empty input', () => {
  assert.deepStrictEqual(chunk([], 3), []);
});

test('returns one chunk when chunkSize is larger than the array', () => {
  assert.deepStrictEqual(chunk([true, false], 5), [[true, false]]);
});

test('throws for non-positive or non-integer chunk sizes', () => {
  assert.throws(() => chunk([1, 2, 3], 0), RangeError);
  assert.throws(() => chunk([1, 2, 3], -1), RangeError);
  assert.throws(() => chunk([1, 2, 3], 1.5), RangeError);
});

test('does not mutate the original array', () => {
  const input = [1, 2, 3, 4, 5];
  chunk(input, 2);
  assert.deepStrictEqual(input, [1, 2, 3, 4, 5]);
});
