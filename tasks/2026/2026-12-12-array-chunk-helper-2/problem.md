# Array Chunk Helper

Write a helper that chunks an array into smaller arrays of a given size.

Signature: `chunk<T>(array: readonly T[], size: number): T[][]`

Edge cases to respect:
- If `size` is not a positive integer, throw a `RangeError`.
- If the input array is empty, return an empty array.
- If `size` is larger than the array length, return an array containing the whole array as a single chunk.
