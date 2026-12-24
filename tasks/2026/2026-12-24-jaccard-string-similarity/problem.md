# String Similarity with Jaccard Index

Implement a function `similarity(a: string, b: string): number` that returns a number between 0 and 1 inclusive, representing how similar two strings are based on the Jaccard index of character bigrams (adjacent pairs).

- Convert both strings to lowercase before processing.
- If both strings produce no bigrams (i.e., either is empty or length 1), return 1 if they are identical (after lowercasing), otherwise 0.
- Otherwise, compute the set of bigrams for each string, then return the size of the intersection divided by the size of the union.

Edge cases to respect:
- Empty strings: `similarity("", "")` should be 1, `similarity("", "a")` should be 0.
- Single character strings: `similarity("a", "a")` should be 1, `similarity("a", "b")` should be 0.
- Identical strings always return 1.

Signature: `similarity(a: string, b: string): number`
