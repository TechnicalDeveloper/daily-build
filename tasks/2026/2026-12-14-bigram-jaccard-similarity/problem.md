# Bigram Jaccard Similarity

Implement a string similarity metric based on the Jaccard index of character bigrams.

Signature:

```python
def similarity(s1: str, s2: str) -> float:
    ...
```

The function must return a float between 0.0 and 1.0 inclusive.

How it works:
- For a string of length 2 or more, build a set of all consecutive 2-character substrings (bigrams).
- For a string of length 1, treat the set as containing that single character.
- The similarity is the size of the intersection of the two sets divided by the size of their union.

Edge cases to respect:
- If both strings are identical, return 1.0 (including two empty strings).
- If one string is empty and the other is not, return 0.0.
- If the two bigram sets have no common elements, return 0.0.
