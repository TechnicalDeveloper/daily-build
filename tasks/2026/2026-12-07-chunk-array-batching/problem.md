# Chunk Array Batching Helper

# Chunk Array Batching Helper

Write a generic function `chunk<T>(array: T[], size: number): T[][]` that splits an array into groups of the specified `size`. It should return a new array of chunks (subarrays), preserving order.

Edge cases to respect:
- If `size` is not a positive integer (i.e., <= 0 or non-integer), throw a `RangeError` with a clear message.
- If the array is empty, return an empty array.
- If `size` is greater than the array length, return a single chunk containing all elements.

## Signature

```ts
export function chunk<T>(array: T[], size: number): T[][];
```
