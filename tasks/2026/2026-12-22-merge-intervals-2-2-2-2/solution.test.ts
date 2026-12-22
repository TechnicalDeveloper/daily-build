import test from "node:test";
import assert from "node:assert";
import { mergeIntervals } from "./solution";

test("merges overlapping intervals", () => {
  assert.deepStrictEqual(mergeIntervals([[1,3],[2,6],[8,10],[15,18]]), [[1,6],[8,10],[15,18]]);
});

test("handles empty input", () => {
  assert.deepStrictEqual(mergeIntervals([]), []);
});

test("merges adjacent intervals", () => {
  assert.deepStrictEqual(mergeIntervals([[1,2],[2,3]]), [[1,3]]);
});

test("handles unsorted and negative intervals", () => {
  assert.deepStrictEqual(mergeIntervals([[5,7],[-2,1],[0,3]]), [[-2,3],[5,7]]);
});
