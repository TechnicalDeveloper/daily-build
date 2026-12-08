# Levenshtein Distance

Implement a function that computes the Levenshtein distance (edit distance) between two strings. The Levenshtein distance is the minimum number of single-character edits (insertions, deletions, or substitutions) required to change one string into the other.

**Signature:** `def levenshtein_distance(s1: str, s2: str) -> int`

**Edge cases to respect:**
- Both strings empty: distance is 0.
- One string empty: distance is length of the non-empty string.
- Case sensitive: 'a' and 'A' are considered different characters.
