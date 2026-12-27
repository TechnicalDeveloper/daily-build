export type SortOrder = 'asc' | 'desc';

export interface SortKey<T> {
  selector: (item: T) => string | number;
  order?: SortOrder;
}

function compareValues(left: string | number, right: string | number): number {
  if ((left as any) < (right as any)) return -1;
  if ((left as any) > (right as any)) return 1;
  return 0;
}

export function stableSortByKeys<T>(
  items: readonly T[],
  keys: readonly SortKey<T>[],
): T[] {
  const direction = (order: SortOrder | undefined): number =>
    order === 'desc' ? -1 : 1;

  return items
    .map((item, index) => ({ item, index }))
    .sort((a, b) => {
      for (const { selector, order } of keys) {
        const comparison = compareValues(selector(a.item), selector(b.item));
        if (comparison !== 0) {
          return comparison * direction(order);
        }
      }

      return a.index - b.index;
    })
    .map(({ item }) => item);
}
