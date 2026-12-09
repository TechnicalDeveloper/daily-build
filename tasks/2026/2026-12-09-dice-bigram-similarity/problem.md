# Dice Bigram Similarity

Write a Python module `solution.py` containing a function:

```python
def similarity(a: str, b: str) -> float:
```

The function computes the Sorensen-Dice coefficient between the character bigram sets of `a` and `b`. A bigram is any two consecutive characters. Use sets so duplicate bigrams are ignored. Return `1.0` when the strings are identical, `0.0` when no bigrams are shared, and a float in `[0.0, 1.0]` otherwise.

Edge cases:
- Both strings empty: return `1.0`.
- One string empty and the other not: return `0.0`.
- Strings shorter than two characters but equal: return `1.0`; if different, return `0.0`.
- Matching is case-sensitive.
