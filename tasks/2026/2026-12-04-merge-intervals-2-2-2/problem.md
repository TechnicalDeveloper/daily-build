# Merge Intervals

Implement `merge_intervals`, a function that takes a list of half-open intervals and returns a new list with overlapping or touching intervals merged.

Signature:

    merge_intervals(intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]

Intervals use the half-open form `[start, end)`, as in Python ranges. The result must be sorted by start.

Edge cases to respect:
- An empty input returns an empty list.
- Input may be unsorted and contain intervals fully contained by another.
- Intervals such as `(1, 2)` and `(2, 3)` touch and merge into `(1, 3)`.
