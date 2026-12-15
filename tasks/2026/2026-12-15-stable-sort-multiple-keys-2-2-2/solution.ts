export function sortByKeys<T>(
  arr: readonly T[],
  keys: Array<(item: T) => string | number>
): T[] {
  const indices = arr.map((_, i) => i);
  indices.sort((a, b) => {
    for (const keyFn of keys) {
      const ka = keyFn(arr[a]);
      const kb = keyFn(arr[b]);
      if (ka < kb) return -1;
      if (ka > kb) return 1;
    }
    return a - b; // stable tie-break by original index
  });
  return indices.map(i => arr[i]);
}
