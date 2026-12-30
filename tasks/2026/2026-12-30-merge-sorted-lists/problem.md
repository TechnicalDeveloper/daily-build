# Merge Sorted Lists

Implement a function that merges two already sorted lists of integers into one new sorted list.

Signature: `def merge_sorted(left: list[int], right: list[int]) -> list[int]`

The input lists are each sorted in ascending order. The returned list must also be sorted in ascending order and contain all elements from both inputs. Duplicates should all be kept.

Edge cases to respect:
- Either input list may be empty.
- The lists may contain duplicate values (including across the two lists).
- The two lists may have very different lengths, and one may be exhausted before the other.

Do not use `sorted()` or `list.sort()`; implement the merge routine yourself using the classic two-pointer technique.
