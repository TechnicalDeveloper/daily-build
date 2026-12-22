# Merge Intervals

Write a function `mergeIntervals(intervals: [number, number][]): [number, number][]` that takes an array of intervals (each interval is a pair `[start, end]` with `start <= end`) and returns a new array with all overlapping intervals merged. Intervals that are adjacent (e.g., `[1,2]` and `[2,3]`) should be merged into one. The input array may be unsorted, may contain negative numbers, and may be empty. Do not mutate the input array. The output should be sorted by start time.

Edge cases:
- Empty input: return `[]`.
- Unsorted input: should be sorted before merging.
- Adjacent intervals (e.g., `[1,2]` and `[2,3]`) should merge because they touch.
- Single interval: return it unchanged.
