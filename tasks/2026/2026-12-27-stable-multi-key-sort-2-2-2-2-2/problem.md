# Stable Sort by Multiple Keys

Implement a generic stable sort by multiple keys.

### Function signature

```ts
export type SortOrder = 'asc' | 'desc';

export interface SortKey<T> {
  selector: (item: T) => string | number;
  order?: SortOrder;
}

export function stableSortByKeys<T>(
  items: readonly T[],
  keys: readonly SortKey<T>[],
): T[];
```

The `keys` array is evaluated left to right: the first key has highest priority, and later keys break ties. The sort must be **stable**, so items that compare equal on all keys keep their original order. `order` can be `'asc'` (default) or `'desc'`.

### Edge cases

- If `keys` is empty, return a copy of `items` in their original order.
- An empty input array returns an empty array.
- Items equal on every supplied key must retain their original relative order.
- The original array must not be mutated.
