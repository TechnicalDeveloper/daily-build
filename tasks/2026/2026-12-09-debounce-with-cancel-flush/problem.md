# Debounce with Cancel and Flush

Build a debounce function in TypeScript. The debounced function should delay invocations until a certain wait period has passed since the last call (trailing edge), or call immediately if `immediate` is `true` (leading edge). The returned debounced function must also expose two methods:
- `cancel()` – cancels any pending invocation.
- `flush()` – immediately invokes the pending call (if any) and clears the timer.

Signature:
```ts
export interface DebouncedFunction<A extends any[], R> {
  (...args: A): void;
  cancel(): void;
  flush(): void;
}

export function debounce<A extends any[], R>(
  func: (...args: A) => R,
  wait: number,
  immediate = false
): DebouncedFunction<A, R>
```

Edge cases to respect:
- Multiple rapid calls should only invoke once after the wait (trailing) or at the first call (immediate).
- `cancel()` must stop a pending trailing call from firing.
- `flush()` must trigger any pending call immediately, even before the wait completes.
