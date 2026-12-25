import test from "node:test";
import assert from "node:assert";
import { chunk } from "./solution";

test("chunks an even array into equal parts", () => {
  assert.deepStrictEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]]);
});

test("keeps leftover items in the final chunk", () => {
  assert.deepStrictEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]);
});

test("returns an empty array for an empty input", () => {
  assert.deepStrictEqual(chunk([], 3), []);
});

test("throws when chunk size is not a positive integer", () => {
  assert.throws(() => chunk([1, 2], 0), RangeError);
  assert.throws(() => chunk([1, 2], -1), RangeError);
  assert.throws(() => chunk([1, 2], 1.5), RangeError);
});

test("handles chunk size larger than the input length", () => {
  assert.deepStrictEqual(chunk(["a", "b"], 5), [["a", "b"]]);
});
