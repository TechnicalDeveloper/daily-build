# Debounce Function with Leading and Trailing Options

Implement a debounce function that delays invoking a function until after `wait` milliseconds have elapsed since the last call. The function should accept an optional options object with `leading` and `trailing` flags. When `leading` is true, the function is invoked on the leading edge (first call in a burst). When `trailing` is true (default), the function is invoked after the wait period with the last set of arguments. The debounced function must preserve the `this` context.

Signature: `export function debounce<A extends any[], R>(fn: (...args: A) => R, wait: number, options?: { leading?: boolean; trailing?: boolean }): (...args: A) => void`

Edge cases:
- Multiple rapid calls should only result in one trailing invocation (if trailing is enabled).
- When `leading` is true, the first call should execute immediately, and subsequent calls during the wait should not trigger another leading invocation.
- The `this` context of the original function must be preserved.
