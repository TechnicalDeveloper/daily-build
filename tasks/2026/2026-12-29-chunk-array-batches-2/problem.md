# Chunk Array Into Batches

Build a batching helper that splits an array into fixed-size chunks.

`export function chunk<T>(items: readonly T[], chunkSize: number): T[][]`

Return a new array of subarrays. Each subarray should contain exactly `chunkSize` items, except the final chunk, which may be smaller. Preserve the original order and do not mutate the input array.

Edge cases:
- If `items` is empty, return `[]`.
- If `chunkSize` is greater than `items.length`, return one chunk containing all items.
- If `chunkSize` is not a positive integer, throw a `RangeError`.
