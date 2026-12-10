# Merge Overlapping Intervals

## Problem

Write a function `mergeIntervals` that takes an array of intervals (each interval is a tuple `[start, end]` of numbers, inclusive) and returns a new array with overlapping or touching intervals merged. The input intervals are not necessarily sorted, and may be unsorted. The output should be sorted by start time.

### Signature

```typescript
export function mergeIntervals(intervals: [number, number][]): [number, number][]
```

### Edge Cases
- Empty input: return `[]`.
- Intervals that touch (e.g., `[1,2]` and `[2,3]`) should be merged into `[1,3]`.
- Intervals that are already non-overlapping should remain unchanged.
- Unsorted input must be handled correctly.
