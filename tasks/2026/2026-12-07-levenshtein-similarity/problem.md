# Normalized Levenshtein Similarity

Implement a normalized Levenshtein similarity metric.

Signature: `def levenshtein_similarity(a: str, b: str) -> float:`

Return `1.0` for identical strings, `0.0` when one string is empty and the other is not, and otherwise `1 - (edit_distance / max(len(a), len(b)))`. The edit distance counts insertions, deletions, and substitutions. The comparison is case-sensitive.

Edge cases to respect:
- Both strings empty -> `1.0`.
- One string empty -> `0.0`.
- The metric is normalized to `[0.0, 1.0]`, with `1.0` meaning identical.
