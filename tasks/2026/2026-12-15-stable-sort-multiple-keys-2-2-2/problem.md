# Stable Sort by Multiple Keys

Write a function `sortByKeys` that performs a stable sort on an array of items using one or more key extractor functions.

**Signature:**
```typescript
function sortByKeys<T>(
  arr: readonly T[],
  keys: Array<(item: T) => string | number>
): T[]
```

The function returns a **new** array with the items sorted. The first key extractor is the primary sort key, the second is the secondary, and so on. The sort must be **stable**: items that compare equal under all provided keys retain their original relative order.

**Edge cases to respect:**
- An empty array should return an empty array.
- An array with a single element should return the same element in a new array.
- Keys can be numbers or strings; the comparison uses JavaScript's `<` and `>` operators.
- The input array must not be mutated.
