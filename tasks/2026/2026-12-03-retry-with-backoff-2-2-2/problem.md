# Retry with Exponential Backoff

# Retry with Backoff

Implement a `withRetry` function that retries an asynchronous operation with exponential backoff.

## Signature

```ts
export interface RetryOptions {
  retries: number;
  baseDelay?: number;       // default 1000ms
  maxDelay?: number;        // default Infinity
  backoffFactor?: number;   // default 2
  shouldRetry?: (error: unknown, attempt: number) => boolean; // default always true
}

export async function withRetry<T>(
  fn: () => Promise<T>,
  options: RetryOptions
): Promise<T>;
```

## Behavior

- Calls `fn` and returns its resolved value on success.
- If `fn` throws/rejects, it will retry up to `retries` times, waiting `baseDelay * factor^attempt` between attempts (capped at `maxDelay`).
- `attempt` is the number of retries already performed (0 on first failure).
- If `shouldRetry` returns `false`, the error is thrown immediately without further retries.
- After exhaust `retries`, the last error is thrown.

## Edge Cases

- `retries` must be non-negative; negative should throw.
- If `retries` is 0, the function is called exactly once.
- `baseDelay` can be 0 for immediate retries.
- `shouldRetry` must be able to inspect the error type to skip retries for certain errors.
