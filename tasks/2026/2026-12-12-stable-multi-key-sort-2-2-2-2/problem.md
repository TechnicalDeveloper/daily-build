# Stable Sort by Multiple Keys

Write a function `multi_sort(items, keys)` that returns a new list sorted by the given key functions in order of precedence. The sort must be stable, meaning that if two items compare equal by all keys, their relative order in the original list is preserved. The function should not modify the input list. If `keys` is empty, return a copy of the original list.

Signature: `def multi_sort(items, keys):`

Edge cases:
- Empty list
- Single item
- Items with equal keys
- Non-numeric keys
