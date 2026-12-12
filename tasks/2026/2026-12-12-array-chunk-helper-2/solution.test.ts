import test from "node:test";
import assert from "node:assert";
import { chunk } from "./solution";

test("chunks an array into equal-sized batches", () => {
  assert.deepStrictEqual(chunk([1,2,3,4,5], 2), [[1,2],[3,4],[5]]);
});

test("returns an empty array for an empty input", () => {
  assert.deepStrictEqual(chunk([], 3), []);
});

test("returns a single chunk when size is larger than the array", () => {
  assert.deepStrictEqual(chunk([1,2,3], 5), [[1,2,3]]);
});

test("chunks with size 1 returns each element as its own chunk", () => {
  assert.deepStrictEqual(chunk([1,2,3], 1), [[1],[2],[3]]);
});

test("throws RangeError for non-positive size", () => {
  assert.throws(() => chunk([1,2,3], 0), RangeError);
  assert.throws(() => chunk([1,2,3], -1), RangeError);
  assert.throws(() => chunk([1,2,3], 1.5), RangeError);
});
