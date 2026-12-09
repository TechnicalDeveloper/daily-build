export interface DebouncedFunction<A extends any[], R> {
  (...args: A): void;
  cancel(): void;
  flush(): void;
}

export function debounce<A extends any[], R>(
  func: (...args: A) => R,
  wait: number,
  immediate = false
): DebouncedFunction<A, R> {
  let timeoutId: ReturnType<typeof setTimeout> | null = null;
  let lastArgs: A | null = null;
  let lastThis: unknown = null;

  const invoke = () => {
    if (lastArgs !== null) {
      func.apply(lastThis, lastArgs);
      lastArgs = null;
      lastThis = null;
    }
    timeoutId = null;
  };

  const debounced = function (this: unknown, ...args: A) {
    if (immediate) {
      if (!timeoutId) {
        func.apply(this, args);
      }
      if (timeoutId) clearTimeout(timeoutId);
      timeoutId = setTimeout(() => {
        timeoutId = null;
      }, wait);
    } else {
      lastArgs = args;
      lastThis = this;
      if (timeoutId) clearTimeout(timeoutId);
      timeoutId = setTimeout(invoke, wait);
    }
  };

  debounced.cancel = () => {
    if (timeoutId) clearTimeout(timeoutId);
    timeoutId = null;
    lastArgs = null;
    lastThis = null;
  };

  debounced.flush = () => {
    if (timeoutId) {
      clearTimeout(timeoutId);
      invoke();
    }
  };

  return debounced;
}
