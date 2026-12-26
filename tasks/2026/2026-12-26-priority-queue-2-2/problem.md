# Priority Queue with Heap

Build a generic min-heap based `PriorityQueue<T>`.

Signature:

```ts
export type Comparator<T> = (a: T, b: T) => number;

export class PriorityQueue<T> {
  constructor(compare: Comparator<T>);
  push(item: T): void;
  pop(): T | undefined;
  peek(): T | undefined;
  size(): number;
  isEmpty(): boolean;
}
```

The comparator returns a negative number when `a` should be dequeued before `b`, zero when they are equal, and a positive number when `b` should be dequeued before `a`.

Edge cases:
- `pop()` and `peek()` on an empty queue return `undefined`.
- The heap must stay consistent after many interleaved `push` and `pop` calls.
- Equal-priority items do not need to preserve insertion order, but they must all be returned before lower-priority items.
