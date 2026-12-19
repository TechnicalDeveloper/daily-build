# Diff Lines (LCS)

Implement a function `diffLines(oldLines: string[], newLines: string[]): string[]` that computes a line-based diff between two arrays of strings. The returned array should represent a minimal edit script, where each element is a string prefixed with:
- `' '` (space) for lines that are unchanged,
- `'-'` for lines present only in `oldLines` (deletions),
- `'+'` for lines present only in `newLines` (insertions).

The diff must be produced using the Longest Common Subsequence (LCS) algorithm. The result must be ordered: unchanged lines appear in order, deletions appear in the order they occur in `oldLines`, and insertions in the order they occur in `newLines`.

Edge cases to respect:
- Both arrays empty → return empty array.
- Arrays identical → return all lines with `' '` prefix.
- Completely different arrays → all deletions from `oldLines` followed by all insertions from `newLines`.
- Duplicate lines are treated as distinct occurrences; they should be matched greedily according to the LCS algorithm.
