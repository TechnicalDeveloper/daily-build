# Pagination Helper

Build a generic pagination helper function `paginate` that given an array, a page number, and a page size, returns a consistent pagination result object.

**Signature:**
```typescript
function paginate<T>(items: T[], page: number, pageSize: number): PaginatedResult<T>
```

Where `PaginatedResult<T>` has:

- `data`: the items on the requested page
- `total`: total number of items
- `page`: the page number that was actually used (clamped to at least 1)
- `pageSize`: the page size actually used (clamped to at least 1, floored)
- `totalPages`: total number of pages
- `hasNext`: whether a next page exists
- `hasPrev`: whether a previous page exists

**Edge cases to respect:**

1. Page numbers less than 1 should be treated as 1; page sizes less than 1 should be treated as 1.
2. Non-integer `page` or `pageSize` must be floored before use.
3. When the array is empty, return `totalPages = 0` and `hasNext`/`hasPrev` as `false`.
4. If `page` exceeds `totalPages`, return an empty `data` array but keep `page` as given (clamped to at least 1) and compute `hasPrev`/`hasNext` correctly.
