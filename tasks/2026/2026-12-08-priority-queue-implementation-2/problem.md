# Priority Queue Implementation

Implement a generic priority queue (binary heap) in TypeScript. The class should support a custom comparator to define ordering (default: ascending numeric/string order).

Signature:
```typescript
export class PriorityQueue<T> {
  constructor(comparator?: (a: T, b: T) => number);
  enqueue(item: T): void;
  dequeue(): T | undefined;
  peek(): T | undefined;
  size(): number;
  isEmpty(): boolean;
  clear(): void;
}
```

Edge cases to respect:
- Calling `dequeue` or `peek` on an empty queue must return `undefined`.
- The queue must handle duplicate priorities gracefully.
- A custom comparator must allow max-heap behavior (e.g., `(a, b) => b - a` for numbers).
