export interface DebounceOptions {
  leading?: boolean;
  trailing?: boolean;
}

export function debounce<A extends any[], R>(
  fn: (...args: A) => R,
  wait: number,
  options: DebounceOptions = {}
): (...args: A) => void {
  let timeoutId: ReturnType<typeof setTimeout> | null = null;
  let lastArgs: A | null = null;
  let lastThis: unknown = null;
  const leading = options.leading ?? false;
  const trailing = options.trailing ?? true;
  let leadingInvoked = false;

  const debounced = function (this: unknown, ...args: A): void {
    lastArgs = args;
    lastThis = this;

    if (timeoutId !== null) {
      clearTimeout(timeoutId);
      timeoutId = null;
    }

    if (leading && !leadingInvoked) {
      leadingInvoked = true;
      const ctx = this;
      const callArgs = args;
      // Clear pending arguments so the trailing call doesn't fire for the leading invocation
      lastArgs = null;
      lastThis = null;
      fn.apply(ctx, callArgs);
    }

    timeoutId = setTimeout(() => {
      timeoutId = null;
      leadingInvoked = false;
      if (trailing && lastArgs !== null) {
        const args = lastArgs;
        const ctx = lastThis;
        lastArgs = null;
        lastThis = null;
        fn.apply(ctx, args);
      }
    }, wait);
  };

  return debounced;
}
