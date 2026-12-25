# Chunk Array Helper

Implement a chunking helper that splits a readonly array into smaller arrays of a fixed size.

Signature: `chunk<T>(items: readonly T[], chunkSize: number): T[][]`

Edge cases to respect:
- An empty input array returns an empty array.
- A non-positive or non-integer `chunkSize` throws a `RangeError`.
- When `chunkSize` is larger than the array length, return a single chunk containing all items.
