# Retry with Backoff

Implement a retry helper that calls an async function and retries it on failure using exponential backoff with optional jitter.

Signature:
```typescript
interface RetryOptions {
  retries?: number;       // maximum additional attempts after the first call (default 3)
  baseDelayMs?: number;   // initial delay in milliseconds (default 1000)
  maxDelayMs?: number;    // maximum delay cap (default 10000)
  factor?: number;        // multiplier for exponential growth (default 2)
  jitter?: boolean;       // if true, adds random jitter between 0 and the computed delay (default true)
}

export async function retryWithBackoff<T>(fn: () => Promise<T>, options?: RetryOptions): Promise<T>
```

Edge cases to respect:
- The function should retry the exact number of times specified by `retries` after the first failed attempt (total attempts = retries + 1).
- If `retries` is 0, it should not retry at all and propagate the original rejection.
- The delay must be capped by `maxDelayMs` and follow exponential growth: `delay = min(baseDelayMs * factor^attempt, maxDelayMs)`.
- It must handle any rejected value (not just `Error` instances).
