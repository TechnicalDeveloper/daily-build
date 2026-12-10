import test from "node:test";
import assert from "node:assert";
import { mergeIntervals } from "./solution";

test("empty intervals", () => {
    assert.deepStrictEqual(mergeIntervals([]), []);
});

test("single interval", () => {
    assert.deepStrictEqual(mergeIntervals([[1, 2]]), [[1, 2]]);
});

test("overlapping intervals", () => {
    assert.deepStrictEqual(
        mergeIntervals([[1, 3], [2, 6], [8, 10], [15, 18]]),
        [[1, 6], [8, 10], [15, 18]]
    );
});

test("unsorted intervals", () => {
    assert.deepStrictEqual(
        mergeIntervals([[5, 7], [1, 3], [2, 4]]),
        [[1, 4], [5, 7]]
    );
});

test("touching intervals merge", () => {
    assert.deepStrictEqual(mergeIntervals([[1, 2], [2, 3]]), [[1, 3]]);
});

test("non-overlapping intervals", () => {
    assert.deepStrictEqual(mergeIntervals([[1, 2], [3, 4]]), [[1, 2], [3, 4]]);
});
