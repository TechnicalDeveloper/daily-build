import test from "node:test";
import assert from "node:assert";
import { chunk } from "./solution";

test("splits array into equal chunks", () => {
  assert.deepStrictEqual(chunk([1, 2, 3, 4, 5, 6], 2), [[1, 2], [3, 4], [5, 6]]);
});

test("handles last chunk smaller than size", () => {
  assert.deepStrictEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]);
});

test("returns single chunk when size > array length", () => {
  assert.deepStrictEqual(chunk([1, 2, 3], 10), [[1, 2, 3]]);
});

test("returns empty array for empty input", () => {
  assert.deepStrictEqual(chunk([], 3), []);
});

test("throws RangeError for non-positive size", () => {
  assert.throws(() => chunk([1, 2, 3], 0), RangeError);
  assert.throws(() => chunk([1, 2, 3], -2), RangeError);
  assert.throws(() => chunk([1, 2, 3], 1.5), RangeError);
});
