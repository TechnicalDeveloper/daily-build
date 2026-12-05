# List Diff Routine

Write a function `diff(a, b)` that takes two lists and returns a list of edit operations to transform `a` into `b`. Each operation is a tuple `(op, value)` where `op` is one of `'same'`, `'del'`, or `'add'`. The operations must appear in order. Use a dynamic programming LCS approach. Handle these edge cases:
- Both lists empty → return `[]`.
- One list empty → produce only `del` (if `a` not empty) or `add` (if `b` not empty).
- Lists with no common elements → produce all `del` followed by all `add`.
- Duplicate elements must be handled correctly (LCS preserves order and multiplicity).
