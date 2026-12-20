# Stable Sort by Multiple Keys

Implement a function `stableSortByKeys` that sorts an array of items by multiple keys, in ascending order. The function must be stable – if two items compare equal (i.e., all key comparisons yield equality), their original order must be preserved.

Signature: `function stableSortByKeys<T>(items: T[], keys: ((item: T) => string | number)[]): T[]`

Edge cases to respect:
1. Empty array: return an empty array.
2. Empty `keys` array: return a copy of the original array (stable, no reordering).
3. Stability: when all keys are equal, the order of elements must remain unchanged relative to the input.

The input array must not be mutated.
