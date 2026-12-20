export function stableSortByKeys<T>(
  items: readonly T[],
  keys: ReadonlyArray<(item: T) => string | number>
): T[] {
  // Clone the input to avoid mutation.
  const result = items.slice();
  result.sort((a, b) => {
    for (const key of keys) {
      const aVal: any = key(a);
      const bVal: any = key(b);
      if (aVal < bVal) return -1;
      if (aVal > bVal) return 1;
    }
    return 0;
  });
  return result;
}
